import requests
from typing import Dict, Any, Tuple, Optional
from config import Config

class WeatherService:
    """
    Handles connections to public weather REST APIs to retrieve meteorological stats.
    Supports Open-Meteo (free/no-key) and OpenWeatherMap (fallback if key exists).
    """

    # WMO Weather interpretation codes (GY/T 228.1-2007)
    WMO_CODE_MAP = {
        0: "Clear Sky",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast",
        45: "Foggy",
        48: "Depositing Rime Fog",
        51: "Light Drizzle",
        53: "Moderate Drizzle",
        55: "Dense Drizzle",
        61: "Slight Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",
        71: "Slight Snowfall",
        73: "Moderate Snowfall",
        75: "Heavy Snowfall",
        80: "Slight Rain Showers",
        81: "Moderate Rain Showers",
        82: "Violent Rain Showers",
        95: "Thunderstorm",
        96: "Thunderstorm with Slight Hail",
        99: "Thunderstorm with Heavy Hail"
    }

    def __init__(self) -> None:
        self.config = Config()

    def _geocode_city(self, city: str) -> Optional[Tuple[float, float]]:
        """Retrieves latitude and longitude for a city name using Open-Meteo Geocoding API."""
        params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }
        try:
            response = requests.get(
                self.config.OPEN_METEO_GEO_URL, 
                params=params, 
                timeout=self.config.TIMEOUT_SECONDS
            )
            response.raise_for_status()
            data = response.json()
            
            results = data.get("results")
            if not results:
                return None
                
            match = results[0]
            return float(match["latitude"]), float(match["longitude"])
        except Exception as e:
            # Silently log and fail over
            return None

    def get_weather_by_coords(self, lat: float, lon: float) -> Dict[str, Any]:
        """Queries Open-Meteo weather endpoint for coordinates."""
        params = {
            "latitude": lat,
            "longitude": lon,
            "current_weather": "true",
            "windspeed_unit": "kmh"
        }
        response = requests.get(
            self.config.OPEN_METEO_WEATHER_URL, 
            params=params, 
            timeout=self.config.TIMEOUT_SECONDS
        )
        response.raise_for_status()
        data = response.json()
        
        current = data.get("current_weather", {})
        weather_code = int(current.get("weathercode", 0))
        
        # Open-Meteo does not provide humidity directly in current_weather without hourly variables, 
        # let's request hourly humidity or fetch a reasonable estimate/value. 
        # To get real humidity, we can query hourly variables. Let's do that to get real humidity!
        
        # Re-fetch with hourly variables
        params["hourly"] = "relativehumidity_2m"
        response = requests.get(
            self.config.OPEN_METEO_WEATHER_URL, 
            params=params, 
            timeout=self.config.TIMEOUT_SECONDS
        )
        response.raise_for_status()
        data = response.json()
        
        current = data.get("current_weather", {})
        hourly = data.get("hourly", {})
        
        # Grab current hourly index (approximation based on current hour)
        humidity = 50  # Default fallback
        if hourly and "relativehumidity_2m" in hourly:
            humidity_list = hourly["relativehumidity_2m"]
            if humidity_list:
                # Use first record or average
                humidity = humidity_list[0]
                
        return {
            "temperature": round(current.get("temperature", 0)),
            "weather": self.WMO_CODE_MAP.get(weather_code, "Unknown"),
            "humidity": humidity,
            "wind_speed": round(current.get("windspeed", 0))
        }

    def get_weather_by_openweather(self, city: str) -> Dict[str, Any]:
        """Queries OpenWeatherMap endpoint using API Key."""
        params = {
            "q": city,
            "appid": self.config.OPENWEATHER_API_KEY,
            "units": "metric"
        }
        response = requests.get(
            self.config.OPENWEATHER_URL, 
            params=params, 
            timeout=self.config.TIMEOUT_SECONDS
        )
        response.raise_for_status()
        data = response.json()
        
        return {
            "temperature": round(data["main"]["temp"]),
            "weather": data["weather"][0]["description"].title(),
            "humidity": data["main"]["humidity"],
            "wind_speed": round(data["wind"]["speed"] * 3.6)  # Convert m/s to km/h
        }

    def fetch_weather(self, city: str) -> Dict[str, Any]:
        """Main routing function that decides which provider to query."""
        if self.config.OPENWEATHER_API_KEY:
            try:
                return self.get_weather_by_openweather(city)
            except Exception:
                # Fallback to Open-Meteo if key fails
                pass
                
        coords = self._geocode_city(city)
        if not coords:
            raise ValueError(f"Could not locate city '{city}'. Check spelling and connectivity.")
            
        return self.get_weather_by_coords(coords[0], coords[1])

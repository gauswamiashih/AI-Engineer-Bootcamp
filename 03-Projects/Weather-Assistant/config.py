import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class to manage weather service parameters and API keys."""
    
    # API endpoints
    OPEN_METEO_GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
    OPEN_METEO_WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
    
    # API key for OpenWeatherMap (optional fallback)
    OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")
    OPENWEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
    
    # Request configurations
    TIMEOUT_SECONDS = 10.0

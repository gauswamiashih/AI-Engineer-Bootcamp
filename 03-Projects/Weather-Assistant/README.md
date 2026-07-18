# Weather Assistant
*A professional, production-ready Command-Line Interface (CLI) application displaying real-time meteorological metrics in a beautifully aligned ASCII card.*

---

## 🎯 Project Goal

Build an interactive terminal dashboard that requests a city location, handles geocoding via public REST endpoints, retrieves temperature, weather description, humidity, and wind stats, and renders them in a centered CLI card.

```text
+-----------------------------------------+
|         Weather Assistant v1.0          |
+-----------------------------------------+
| Enter City: Ahmedabad                   |
|                                         |
| Temperature : 34°C                      |
| Weather     : Clear Sky                 |
| Humidity    : 52%                       |
| Wind Speed  : 12 km/h                   |
+-----------------------------------------+
```

---

## 🛠️ Technology Stack & APIs

1. **Python 3.10+**: Core programming logic.
2. **REST API (Open-Meteo)**: Free, keyless geocoding and forecast querying.
3. **REST API (OpenWeatherMap)**: Optional fallback integration via `.env` credentials.
4. **python-dotenv**: Handles environmental credentials loading.

---

## 🚀 Execution Instructions

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Configure API Keys (Optional):**
   Open `.env` and add your OpenWeatherMap key if desired. If empty, the app defaults to Open-Meteo.
3. **Run the Application:**
   ```bash
   python main.py
   ```

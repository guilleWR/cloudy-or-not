import httpx

class WeatherService:

    def __init__(self, url):
        self.forecast_url = url

    def get_weather_information(self, latitude: float, longitude: float) -> dict:
        params = {
            'latitude': latitude, 
            'longitude': longitude, 
            'current': [
                'temperature_2m', 
                'relative_humidity_2m', 
                'wind_speed_10m', 
                'apparent_temperature'
            ],
            'timezone': "Europe/Madrid" 
        }
        response = httpx.get(self.forecast_url, params=params)
        response.raise_for_status()

        data = response.json()
        current = data["current"]
        units = data["current_units"]

        return {
            "latitude": latitude,
            "longitude": longitude,
            "current temperature": current["temperature_2m"],
            "apparent temperature": current["apparent_temperature"],
            "temperature unit": units["temperature_2m"],
            "relative humidity": current["relative_humidity_2m"],
            "humidity unit": units["relative_humidity_2m"],
            "wind velocity": current["wind_speed_10m"],
            "velocity unit": units["wind_speed_10m"],
            "time": current["time"],
        }
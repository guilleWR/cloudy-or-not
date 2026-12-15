from fastapi import APIRouter, Depends, HTTPException
from models.models import Location
from deps import get_weather_service, get_geocoding_service
from services.weather_service import WeatherService
from services.geocoding_service import GeocodingService

from exceptions.cityNotFoundException import CityNotFoundError


router = APIRouter()

@router.get("/weather")
def get_weather(
    latitude: float, 
    longitude:float, 
    weather_service: WeatherService = Depends(get_weather_service)
):
    return weather_service.get_weather_information(latitude, longitude)

@router.get("/cities")
def get_cities(
    city_name: str, 
    geocoding_service: GeocodingService = Depends(get_geocoding_service)
):
    return geocoding_service.get_cities(city_name)


# Actualizar: este deberia ser query y no param (debe ser id?=...)
@router.get("/weatherr")
def get_weather_by_city_id(
    id: int,
    weather_service: WeatherService = Depends(get_weather_service),
    geocoding_service: GeocodingService = Depends(get_geocoding_service)
):
    # comprobar que existe id
    
    try:
        city = geocoding_service.get_city_by_id(id)
    except CityNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

    latitude, longitude = geocoding_service.get_latitude_longitude(city)

    return weather_service.get_weather_information(latitude, longitude)
        
    # si existe obtener su lat y long y pasarlo a weather service
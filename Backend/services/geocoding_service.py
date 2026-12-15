import httpx
from exceptions.cityNotFoundException import CityNotFoundError

class GeocodingService:

    MAX_NUMBER_CITIES = 5


    def __init__(self, url):
        self.geocoding_url = url

    # Puede devolver un 400 location not found
    # si el id es demasiado largo --> Value was not of type 'Int32'
    def get_city_by_id(self, id: int):
        url = self.geocoding_url + "get"
        params = {'id': id}
        resp = httpx.get(url, params=params)
        city = resp.json()

        if not city.get("name"):
            raise CityNotFoundError("City not found")

        return city

    def get_latitude_longitude(seld, city: dict) -> tuple[float, float]:
        latitude = city.get("latitude")
        longitude = city.get("longitude")
        return latitude, longitude
    

    def get_cities(self, city: str) -> dict:
        self.geocoding_url += "search" # Hay que mejorra esto en una variable o algo
        params = {'name': city}
        resp = httpx.get(self.geocoding_url, params=params)
        dic = resp.json()

        if not dic.get("results"):
            cities = []
        else :
            cities = self._search_cities(self.MAX_NUMBER_CITIES, dic.get("results"))
        
        return {'cities': cities}


    def _search_cities(self, max_cities: int, cities: list) -> list:
        counter = 0
        results = []
        for city in cities:
            results.append(self._filter_city(city))
            counter+=1
            if counter == max_cities:
                break

        return results

    def _filter_city(self, city: dict) -> dict:
        filtered_city = {
            'id': city.get("id"),
            'name': city.get("name"),
            'country': city.get("country"),
            'latitude': city.get("latitude"),
            'longitude': city.get("longitude")
        }
        # If a region exists we add it
        if city.get("admin1"): 
            filtered_city["region"] = city.get("admin1")

        return filtered_city

  
from os import name


class Brewery:
    def __init__(self, id: str, name: str, brewery_type: str, address_1: str|None, address_2: str|None, address_3: str|None, city: str, state_province: str, postal_code: str, country: str, longitude: float, latitude: float, phone: str|None, website_url: str|None, state: str, street: str|None):
        self.id = id
        self.name = name
        self.brewery_type = brewery_type
        self.address_1 = address_1
        self.address_2 = address_2
        self.address_3 = address_3
        self.city = city
        self.state = state_province
        self.postal_code = postal_code
        self.country = country
        self.longitude = longitude
        self.latitude = latitude
        self.phone = phone
        self.website_url = website_url
        self.state = state
        self.street = street
        if
    def __str__(self):
        return f"Brewery: id: {self.id}, name: {self.name}, Type of brewery: {self.brewery_type}, Primary street address : {self.address_1}, Secondary address line: {self.address_2}, Third address line: {self.address_3}, City name: {self.city}, State or province: {self.state_province}, Postal or ZIP code: {self.postal_code}, Country name: {self.country}, Longtitude: {self.longtitude}, Latitude: {self.latitude}, Contact phone number: {self.phone}, Brewery Website URL: {self.website_url}, State abbreviation or name: {self.state}, Street address: {self.street}"

import requests
def get_breweries_from_api() -> list:
    url = "https://api.openbrewerydb.org/v1/breweries"
    return requests.get(url).json()

def brewery_factory(breweries: list) -> List[Brewery]:
    result = []

    for brewery in breweries:
        obj = Brewery(
            name=brewery
        )

def main():
    breweries = get_breweries_from_api()
    breweries = breweries_factory(breweries)

main()



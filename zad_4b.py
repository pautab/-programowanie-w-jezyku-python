from typing import List
import requests
import argparse


url = "https://api.openbrewerydb.org/v1/breweries"


class Brewery:
    def __init__(
            self,
            id: str,
            name: str,
            brewery_type: str,
            address_1: str | None,
            address_2: str | None,
            address_3: str | None,
            city: str,
            state_province: str,
            postal_code: str,
            country: str,
            longitude: float | None,
            latitude: float | None,
            phone: str | None,
            website_url: str | None,
            state: str,
            street: str | None
    ):
        self.id = id
        self.name = name
        self.brewery_type = brewery_type
        self.address_1 = address_1
        self.address_2 = address_2
        self.address_3 = address_3
        self.city = city
        self.state_province = state_province
        self.postal_code = postal_code
        self.country = country
        self.longitude = longitude
        self.latitude = latitude
        self.phone = phone
        self.website_url = website_url
        self.state = state
        self.street = street

    def __str__(self):
        return (
            f"Brewery: id: {self.id}, "
            f"name: {self.name}, "
            f"Type of brewery: {self.brewery_type}, "
            f"Primary street address : {self.address_1}, "
            f"Secondary address line: {self.address_2}, "
            f"Third address line: {self.address_3}, "
            f"City name: {self.city}, "
            f"State or province: {self.state_province}, "
            f"Postal or ZIP code: {self.postal_code}, "
            f"Country name: {self.country}, "
            f"Longitude: {self.longitude}, "
            f"Latitude: {self.latitude}, "
            f"Contact phone number: {self.phone}, "
            f"Brewery Website URL: {self.website_url}, "
            f"State abbreviation or name: {self.state}, "
            f"Street address: {self.street}"
        )


def get_breweries_from_api(city: str|None) -> list:
    if city is not None:
        return requests.get(f"{url}?by_city={city}").json()

    return requests.get(url).json()


def brewery_factory(breweries: list) -> List[Brewery]:
    result: List[Brewery] = []

    for brewery in breweries:
        obj = Brewery(
            id=brewery.get("id"),
            name=brewery.get("name"),
            brewery_type=brewery.get("brewery_type"),
            address_1=brewery.get("address_1"),
            address_2=brewery.get("address_2"),
            address_3=brewery.get("address_3"),
            city=brewery.get("city"),
            state_province=brewery.get("state_province"),
            postal_code=brewery.get("postal_code"),
            country=brewery.get("country"),
            longitude=brewery.get("longitude"),
            latitude=brewery.get("latitude"),
            phone=brewery.get("phone"),
            website_url=brewery.get("website_url"),
            state=brewery.get("state"),
            street=brewery.get("street"),
        )
        result.append(obj)

    return result


def get_args():
    parser = argparse.ArgumentParser(description="Description of your program")
    parser.add_argument("-c", "--city", help="Filter brewery by city", required=False)
    return vars(parser.parse_args())


def main():
    args = get_args()
    breweries = get_breweries_from_api(city=args["city"])

    print(f"{breweries}")
    print(f"{len(breweries)}")


main()
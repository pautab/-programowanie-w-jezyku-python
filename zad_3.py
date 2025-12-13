class Property:
    def __init__(self, area: float, rooms: int, price: float, address: str):
        self.area = area
        self.rooms = rooms
        self.price = price
        self.address = address

    def __str__(self):
        return f"Property: {self.area} m2, rooms: {self.rooms}, price: {self.price}, address: {self.address}"

class House(Property):
    def __init__(self, area: float, rooms: int, price: float, address: str, plot: int):
        super().__init__(area, rooms, price, address)
        self.plot = plot

    def __str__(self):
        return f"House: {self.area} m2, rooms: {self.rooms}, plot: {self.plot} m2, price: {self.price}, address: {self.address}"

class Flat(Property):
    def __init__(self, area: float, rooms: int, price: float, address: str, floor: int):
        super().__init__(area, rooms, price, address)
        self.floor = floor

    def __str__(self):
        return f"Flat: {self.area} m2, rooms: {self.rooms}, floor: {self.floor}, price: {self.price}, address: {self.address}"

house = House(120.0, 5, 600000, "Katowice, Brynowska 10", 400)
flat = Flat(35.0, 1, 350000, "Włocławek, Radomska 14", 4)

print(house)
print(flat)





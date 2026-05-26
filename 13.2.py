class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
    def describe_restaurant(self):
        print(f"Название ресторана: {self.restaurant_name}\nКухня: {self.cuisine_type}")
    def open_restaurant(self):
        print(f'Ресторан "{self.restaurant_name}" открыт!')

shawarma = Restaurant("Шаверма от Шера", "Петербургская")
shawarma.describe_restaurant()

print()

mcdocneck = Restaurant("Макдокнек", "Американская")
mcdocneck.describe_restaurant()

print()

zabegalovka = Restaurant("Забегаловка", "Уличная")
zabegalovka.describe_restaurant()
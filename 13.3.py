class Restaurant:
    def __init__(self, restaurant_name, cuisine_type, restaurant_rating):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.restaurant_rating = restaurant_rating
    def describe_restaurant(self):
        print(f"Название ресторана: {self.restaurant_name}\nКухня: {self.cuisine_type}\nРейтинг: {self.restaurant_rating}/5")
    def change_restaurant_rating(self, restaurant_new_rating):
        self.restaurant_rating = restaurant_new_rating
        print(f"После вашей оценки новый рейтинг ресторана: {self.restaurant_rating}/5")

shawarma = Restaurant("Шаверма от Шера", "Петербургская", "5")

mcdocneck = Restaurant("Макдокнек", "Американская", "3")

zabegalovka = Restaurant("Забегаловка", "Уличная", "4")

restaurant_dict = {"1": shawarma, "2": mcdocneck, "3": zabegalovka}

restaurant = input(f'Вы можете оценить один из трёх ресторанов:\n1. {shawarma.restaurant_name}\n2. {mcdocneck.restaurant_name}\n3. {zabegalovka.restaurant_name}\n\nКакой вы хотите оценить? (напишите порядковый номер ресторана): ')
print(f'Текущий рейтинг ресторана "{restaurant_dict[restaurant].restaurant_name}": {restaurant_dict[restaurant].restaurant_rating}/5')
rate = input(f'На сколько Вы оцените "{restaurant_dict[restaurant].restaurant_name}" (от 1 до 5): ')
restaurant_dict[restaurant].change_restaurant_rating(rate)

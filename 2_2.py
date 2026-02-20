# Exercise 1
class Cat:
    def __init__(self):
        self.state = "спит"

    def get_state(self):
        return self.state


# Exercise 2
class Book:
    def __init__(self, title):
        self.title = title
    
    def get_tile(self):
        return self.title
    

# Exercise 3
class User:
    def __init__(self, username, age):
        self.username = username
        self.age = age

    def get_info(self):
        return f"Имя: {self.username}, Возраст: {self.age}"
    

# Exercise 4
class Dog:
    def __init__(self, name):
        self.name = name
    
    def bark(self):
        return f"{self.name} лает: Гав-гав!"
    
# Exercise 5
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_total_price(self):
        return self.price * self.quantity
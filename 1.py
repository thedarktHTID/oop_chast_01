class Dog:
    def bark(self):
        print("Гав-гав!")

my_dog = Dog()
my_dog.bark()

another_dog = Dog()
another_dog.bark()

s = ''
Dog.bark(s)
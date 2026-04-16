# 1-mashq
class Car:
    def __init__(self, name):
        self.name = name

car1 = Car("BMW")
print(car1.name)
# 2-mashq
class Car:
    def start(self):
        print("Mashina ishga tushdi")

c = Car()
c.start()
# 3-mashq
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p = Person("Ali", 20)
print(p.name, p.age)
# 4-mashq
class User:
    def __init__(self, name="Guest"):
        self.name = name

u = User()
print(u.name)
# 5-mashq
class Bank:
    def __init__(self):
        self.__balance = 0

    def show(self):
        return self.__balance

b = Bank()
print(b.show())

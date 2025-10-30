# class Cars:
#
#     def __init__(self, brand, model,):
#         self.brand = brand
#         self.model = model
#
#     def display(self):
#         print("brand is " + self.brand)
#         print("model is " + self.model)
#
#     def start(self):
#         print("The " + self.model, self.brand + "is starting")
#
#
# class Electric_cars(Cars):
#     def __init__(self, brand, model, battery_capacity):
#         super().__init__(brand, model)
#         self.battery_capacity = battery_capacity
#
#     def charge(self):
#         print("The " + self.model, self.brand + "is charging")
#
# x = Cars("bmw", "a class")
# x.display()
#
# y = Electric_cars("audi", "z class", "100kwh")
# y.display()
# x.start()
###############################################################################

class animals:
    def __init__(self, name, gender):
        self.name = name
        self.gender = gender

    def display(self):
        print(f"animal details : {self.name}, {self.gender}")

    def running(self):
        print(f"{self.name} is running")

class humans(animals):
    def __init__(self, name, age, gender):
        super().__init__(name, gender)
        self.name = name
        self.age = age
        self.gender = gender

    def laughing(self):
        print(f"{self.name} is laughing")


x = humans("nameer", 26, "male")
x.display()
x.running()
x.laughing()
y = animals("lion", "female")
y.display()
y.running()

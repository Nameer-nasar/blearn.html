class Myfamily:
    year = 2023

    def __init__(self,name, gender, age , place):
        self.name = name
        self.gender = gender
        self.age = age
        self.place = place

    @staticmethod
    def welcome():
        print("welcome to my family")

    @classmethod
    def add_year(cls):
        cls.year = cls.year + 1

    def add_age(self):
        self.age = self.age + 1

    def relocate_place(self, place):
        self.place = place

    def display(self):
        print("year = " + str(Myfamily.year))
        print("name  = " + self.name)
        print("gender = " + self.gender)
        print("age =" + str(self.age))
        print("place = " + self.place)
        print("___________________________")

x = Myfamily("Nazar", "Male", 55, "ics")
y = Myfamily("Minaj", "female", 45, "ics")
z = Myfamily("Najiya", "female", 18, "ics")









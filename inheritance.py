class baseclass:
    def hi(self, name):
        self.name = name
print("The " + self.model, self.brand + "is charging")
print f"The {self.brand} {self.model} is charging"
class subclass(baseclass):
    def welcome(self):
        print("welcome")

    def hello(self):
        print("hello "+self.name)

x = subclass()
x.welcome()
x.hi("nameer")
x.hello()

y = subclass()
y.welcome()
y.hi("ansila")
y.hello()
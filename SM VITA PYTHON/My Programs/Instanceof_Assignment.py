class Animal:
    def makeSound(self):
        print('Animal Making sound')

class Dog(Animal):
    def makeSound(self):
        print('Dog Making sound')

class Cat(Animal):
    def makeSound(self):
        print('Cat Making sound')

class Tiger(Animal):
    def makeSound(self):
        print('Tiger Roar')
    def hunting(self):
        print('Hunting')


def perform(obj):
    obj.makeSound()
    if isinstance(obj, Tiger):
        obj.hunting()

t  = Tiger()
d = Dog()
c = Cat()
perform(t)
perform(d)
perform(c)











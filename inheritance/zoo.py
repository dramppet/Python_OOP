class Animal:
    def __init__(self, name: str):
        self.name = name

class Reptile(Animal):
    ...

class Lizard(Reptile):
    ...

class Snake(Reptile):
    ...

class Mammal(Animal):
    ...

class Gorilla(Mammal):
    ...

class Bear(Mammal):
    ...

mammal = Mammal("Stella")

print(mammal.__class__.__bases__[0].__name__)

print(mammal.name)

lizard = Lizard("John")

print(lizard.__class__.__bases__[0].__name__)

print(lizard.name)

bear=Bear('Tom')

print(Bear.mro())
print(Bear.__mro__)

print(issubclass(Bear,Mammal))
print(isinstance(bear,Reptile))
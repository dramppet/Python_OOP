class Vehicle:
    DEFAULT_FUEL_CONSUMPTION: float = 1.25

    def __init__(self,fuel: float, horse_power: int):
        self.fuel = fuel
        self.horse_power = horse_power
        self.fuel_consumption = self.DEFAULT_FUEL_CONSUMPTION

    def drive(self,kilometers:int) -> None:
        if self.fuel - kilometers * self.fuel_consumption >= 0:
            self.fuel -= self.fuel_consumption * kilometers


class Motorcycle(Vehicle):
    ...


class RaceMotorcycle(Motorcycle):
    DEFAULT_FUEL_CONSUMPTION: float = 8
    ...


class CrossMotorcycle(Motorcycle):
    ...


class Car(Vehicle):
    DEFAULT_FUEL_CONSUMPTION: float = 3
    ...


class FamilyCar(Car):
    ...


class SportCar(Car):
    DEFAULT_FUEL_CONSUMPTION: float = 10
    ...

vehicle = Vehicle(50, 150)

print(Vehicle.DEFAULT_FUEL_CONSUMPTION)

print(FamilyCar.DEFAULT_FUEL_CONSUMPTION)

print(vehicle.fuel)

print(vehicle.horse_power)

print(vehicle.fuel_consumption)

vehicle.drive(100)

print(vehicle.fuel)

family_car = FamilyCar(150, 150)

family_car.drive(50)

print(family_car.fuel)

family_car.drive(50)

print(family_car.fuel)

print(family_car.__class__.__bases__[0].__name__)

car = FamilyCar(150,150)
Car.DEFAULT_FUEL_CONSUMPTION =11
print(car.DEFAULT_FUEL_CONSUMPTION)
print(car.fuel_consumption)
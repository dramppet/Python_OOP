from jsonschema.benchmarks.const_vs_enum import value

from encapsulation.piza.project.dough import Dough
from typing import Dict

from encapsulation.piza.project.topping import Topping


class Pizza:
    def __init__(self, name: str, dough: Dough, max_number_of_topping: int):
        self.name = name
        self.dough = dough
        self.max_number_of_topping = max_number_of_topping
        self.toppings: Dict[str:float] = {}

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value: str):
        if not value:
            raise ValueError("The name cannot be an empty string")

        self.__name = value

    @property
    def dough(self):
        return self.__dough

    @dough.setter
    def dough(self, value: Dough):
        if value is None:
            raise ValueError("You should add dough to the pizza")
        self.__dough = value

    @property
    def max_number_of_topping(self):
        return self.__max_number_of_topping

    @max_number_of_topping.setter
    def max_number_of_topping(self, value: int):
        if value <= 0:
            raise ValueError("The maximum number of toppings cannot be less or equal to zero")

        self.__max_number_of_topping = value

    def add_topping(self, topping: Topping):
        if len(self.toppings) == self.max_number_of_topping:
            raise ValueError("Not enough space for another topping")

        if topping.topping_type not in self.toppings:
            self.toppings[topping.topping_type] = 0

        self.toppings[topping.topping_type] += topping.weight

    def calculate_total_weight(self):
        return sum(self.toppings.values()) + self.dough.weight


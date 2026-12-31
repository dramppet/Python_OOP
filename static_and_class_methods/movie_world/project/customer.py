from typing import List
from dvd import DVD


class Customer:
    def __init__(self, name: str, age: int, id_customer: int):
        self.name = name
        self.age = age
        self.id = id_customer
        self.rented_dvds:List[DVD] = []

    def __repr__(self):
        return (f"{id}: {self.name} of age {self.age} has {len(self.rented_dvds)} "\
                f"rented DVD's ({', '.join(d.name for d in self.rented_dvds)})")


from __future__ import annotations


class Hero:
    def __init__(self, name: str, health: int) -> None:
        self.name = name
        self.health = health

    def defend(self, damage: int) -> str | None:
        if damage <= 0:
            raise ValueError("Damage must be greater than 0")

        self.health = max(0, self.health - damage)

        if self.health == 0:
            return f"{self.name} was defeated"

        return None

    def heal(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")

        if not self.is_alive():
            raise ValueError("Defeated heroes cannot heal")

        self.health = min(100, self.health + amount)

    def is_alive(self) -> bool:
        return self.health > 0

    def attack(self, target: Hero, damage: int) -> str | None:
        if not self.is_alive():
            raise ValueError("Defeated heroes cannot attack")

        return target.defend(damage)

    def revive(self) -> None:
        if self.is_alive():
            raise ValueError("Hero is already alive")

        self.health = 100

    def __str__(self) -> str:
        return f"{self.name} - {self.health} HP"

hero1 = Hero("Peter", 100)
hero2 = Hero("John", 100)

hero1.attack(hero2, 40)

print(hero1)
print(hero2)

print(hero1.attack(hero2, 60))
print(hero2.is_alive())

hero2.revive()

print(hero2)
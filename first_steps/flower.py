class Flower:
    def __init__(self, name: str, water_requirements: int) -> None:
        self.name = name
        self.water_requirements = water_requirements
        self.water_quantity = 0
        self.is_happy = False

    def water(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError('Quantity must be positive')

        self.water_quantity += quantity

        if self.water_quantity >= self.water_requirements:
            self.is_happy = True

    def status(self) -> str:
        if self.is_happy:
            return f'{self.name} is happy'

        return f'{self.name} is not happy'

    def needs_water(self) -> bool:
        return self.water_quantity < self.water_requirements

    def reset(self) -> None:
        self.water_quantity = 0
        self.is_happy = False

    def rename(self, new_name: str) -> None:
        if not new_name.strip():
            raise ValueError('Name must not be empty')

        self.name = new_name.strip()

    def get_water_needed(self) -> int:
        return max(0,self.water_requirements -self.water_quantity)

    def get_water_percentage(self) -> float:
        return min(100.0,self.water_quantity / self.water_requirements * 100)

    def evaporate(self,quantity:int) -> None:
        self.water_quantity -= quantity
        self.is_happy=True

    def __str__(self) -> str:
        return f'The flower {self.name} is {self.is_happy}'

flower = Flower("Lilly", 100)
flower.water(70)

print(flower.get_water_needed())      # 30
print(flower.get_water_percentage()) # 70.0

flower.water(30)
flower.evaporate(20)

print(flower.needs_water())          # True
print(flower.get_water_needed())      # 20
print(flower.status())               # Lilly is not happy


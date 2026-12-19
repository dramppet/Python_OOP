class Car:
    def __init__(self, name: str, model: str, engine: str) -> None:
        self.name = name
        self.model = model
        self.engine = engine
        self.speed = 0
        self.max_speed = 220
        self.is_running = False

    def start_engine(self) -> None:
        self.is_running = True

    def stop_engine(self) -> None:
        self.is_running = False
        self.speed = 0

    def accelerate(self, amount: int) -> None:
        if amount <= 0 :
            raise ValueError('Amount must be positive')

        if not self.is_running:
            return

        self.speed = min(self.speed + amount, self.max_speed)

    def brake(self,amount) -> None:
        if amount <= 0:
            raise ValueError('Amount must be positive')

        self.speed = max(0,self.speed - amount)

    def get_info(self) -> str:
        return f'This is {self.name} {self.model} with engine {self.engine}'


car = Car("Kia", "Rio", "1.3L B3 I4")


car.start_engine()
car.accelerate(100)
car.brake(30)

print(car.speed)       # 70
print(car.is_running)  # True

car.stop_engine()

print(car.speed)       # 0
print(car.is_running)

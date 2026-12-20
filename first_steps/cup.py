class Cup:
    def __init__(self, size: int, quantity: int) -> None:
        if size <= 0:
            raise ValueError("Size must be greater than 0")

        if not 0 <= quantity <= size:
            raise ValueError("Invalid quantity")

        self.size = size
        self.quantity = quantity

    def fill(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")

        if self.quantity + quantity <= self.size:
            self.quantity += quantity

    def status(self) -> int:
        return self.size - self.quantity

    def is_full(self) -> bool:
        return self.quantity == self.size

    def is_empty(self) -> bool:
        return self.quantity == 0

    def empty(self) -> None:
        self.quantity = 0

    def drink(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")

        if amount > self.quantity:
            raise ValueError("Not enough liquid")

        self.quantity -= amount

    def get_fill_percentage(self) -> float:
        return self.quantity / self.size * 100

    def __str__(self) -> str:
        return f"Cup: {self.quantity}/{self.size} ml"
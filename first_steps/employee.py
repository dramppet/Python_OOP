class Employee:
    def __init__(
            self,
            id: int,
            first_name: str,
            last_name: str,
            salary: int
    ) -> None:

        if id <= 0:
            raise ValueError("ID must be positive")

        if not first_name.strip():
            raise ValueError("First name cannot be empty")

        if not last_name.strip():
            raise ValueError("Last name cannot be empty")

        if salary < 0:
            raise ValueError("Salary cannot be negative")

        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def get_full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    def get_annual_salary(self) -> int:
        return self.salary * 12

    def raise_salary(self, amount: int) -> int:
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")

        self.salary += amount
        return self.salary

    def decrease_salary(self, amount: int) -> int:
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")

        if amount > self.salary:
            raise ValueError("Insufficient salary")

        self.salary -= amount
        return self.salary

    def get_monthly_salary(self) -> int:
        return self.salary

    def get_annual_bonus(self, percent: float) -> float:
        if not 0 <= percent <= 100:
            raise ValueError("Percent must be between 0 and 100")

        return self.get_annual_salary() * percent / 100

    def change_last_name(self, last_name: str) -> None:
        if not last_name.strip():
            raise ValueError("Last name cannot be empty")

        if last_name == self.last_name:
            raise ValueError("Last name is already the same")

        self.last_name = last_name

    def has_higher_salary(self, other: "Employee") -> bool:
        return self.salary > other.salary

    def __str__(self) -> str:
        return f"{self.id} {self.get_full_name()} - {self.salary}"


employee1 = Employee(1, "John", "Smith", 1500)
employee2 = Employee(2, "Peter", "Brown", 2000)

print(employee1.has_higher_salary(employee2))
print(employee1.get_annual_bonus(10))
print(employee1.decrease_salary(200))
print(employee1)
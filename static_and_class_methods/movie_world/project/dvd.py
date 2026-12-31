from calendar import month_name
from operator import ifloordiv

from select import select


class DVD:
    def __init__(self, name: str, id_dvd: int, creation_year: int, creation_month: str, age_registration: int):
        self.name = name
        self.id = id_dvd
        self.creation_year = creation_year
        self.creation_month = creation_month
        self.age_registration = age_registration
        self.is_rented: bool = False

    @classmethod
    def from_date(cls, id_dvd: int, name: str, date: str, age_restriction: int):
        day, month, year = [int(x) for x in date.split('.')]

        return cls(id_dvd, name, year, month_name[month], age_restriction)

    def __repr__(self):
        return (f"{self.id}: {self.name} "\
                f"({self.creation_month} {self.creation_year})"\
                f" has age restriction {self.age_registration}. Status: {'rented'if self.is_rented else 'not rented'}")

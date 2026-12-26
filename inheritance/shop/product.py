class Product:
    QUANTITY = 50
    def __init__(self,name:str,quantity:int):
        self.name = name
        self.quantity = quantity

    def decrease(self,quantity):
        ...

    def increase(self,quantity):
        ...

    def __repr__(self):
        return self.name
from encapsulation.product.project.beverage.hot_beverage import HotBeverage


class Coffee(HotBeverage):
    MILLILITERS: int = 50
    PRICE: float = 3.5

    def __init__(self, name: str, coffeine: float):
        super().__init__(name,Coffee.PRICE,Coffee.MILLILITERS)
        self.__coffeine = coffeine

    @property
    def coffeine(self):
        return self.__coffeine
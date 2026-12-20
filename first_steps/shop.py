class Shop:
    def __init__(self, name: str, items: list[str]) -> None:
        self.name = name
        self.items = items.copy()

    def get_items_count(self) -> int:
        return len(self.items)

    def contains_item(self, item: str) -> bool:
        return any(
            i.casefold() == item.casefold()
            for i in self.items
        )

    def add_item(self, item: str) -> None:
        if not item.strip():
            raise ValueError("Item cannot be empty")

        if self.contains_item(item):
            raise ValueError("Item already exists")

        self.items.append(item)

    def remove_item(self, item: str) -> None:
        for i in self.items:
            if i.casefold() == item.casefold():
                self.items.remove(i)
                return

        raise ValueError("Item does not exist")

    def get_items(self) -> list[str]:
        return self.items.copy()

    def clear_items(self) -> None:
        self.items.clear()

    def __str__(self) -> str:
        return f"Shop: {self.name}, Items: {', '.join(self.items)}"
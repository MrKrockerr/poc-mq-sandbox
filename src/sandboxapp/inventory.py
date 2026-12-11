"""A tiny in-memory inventory."""

from dataclasses import dataclass, field


@dataclass
class Item:
    name: str
    price: float
    quantity: int = 0


@dataclass
class Inventory:
    items: dict[str, Item] = field(default_factory=dict)
    low_stock_threshold: int = 5

    def add(self, name: str, price: float, quantity: int = 1) -> None:
        if name in self.items:
            self.items[name].quantity += quantity
            self.items[name].price = price
        else:
            self.items[name] = Item(name, price, quantity)

    def remove(self, name: str, quantity: int = 1) -> None:
        if quantity > self.quantity(name):
            raise ValueError(
                f"cannot remove {quantity} of '{name}'; only {self.quantity(name)} in stock"
            )
        self.items[name].quantity -= quantity

    def quantity(self, name: str) -> int:
        item = self.items.get(name)
        return item.quantity if item else 0

    def total_value(self) -> float:
        return sum(i.price * i.quantity for i in self.items.values())

    def low_stock(self) -> list[str]:
        return sorted(n for n, i in self.items.items() if i.quantity < self.low_stock_threshold)

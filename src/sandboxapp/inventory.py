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

    def to_dict(self) -> dict:
        return {
            "items": {
                name: {"name": item.name, "price": item.price, "quantity": item.quantity}
                for name, item in self.items.items()
            },
            "low_stock_threshold": self.low_stock_threshold,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Inventory":
        if not isinstance(data, dict) or set(data.keys()) != {"items", "low_stock_threshold"}:
            raise ValueError(f"invalid Inventory data: {data!r}")
        items = {}
        for name, item_data in data["items"].items():
            if not isinstance(item_data, dict) or set(item_data.keys()) != {
                "name",
                "price",
                "quantity",
            }:
                raise ValueError(f"invalid Item data for '{name}': {item_data!r}")
            items[name] = Item(**item_data)
        return cls(items=items, low_stock_threshold=data["low_stock_threshold"])

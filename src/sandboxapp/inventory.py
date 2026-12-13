"""A tiny in-memory inventory."""

from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal


@dataclass
class Item:
    name: str
    price: float
    quantity: int = 0
    low_stock_threshold: int | None = None


@dataclass
class Inventory:
    items: dict[str, Item] = field(default_factory=dict)
    low_stock_threshold: int = 5

    def add(
        self,
        name: str,
        price: float,
        quantity: int = 1,
        threshold: int | None = None,
    ) -> None:
        if name in self.items:
            self.items[name].quantity += quantity
            self.items[name].price = price
            if threshold is not None:
                self.items[name].low_stock_threshold = threshold
        else:
            self.items[name] = Item(name, price, quantity, threshold)

    def set_low_stock_threshold(self, name: str, threshold: int | None) -> None:
        """Set (or clear, with None) a per-item low-stock threshold override."""
        self.items[name].low_stock_threshold = threshold

    def remove(self, name: str, quantity: int = 1) -> None:
        current = self.quantity(name)
        if quantity > current:
            raise ValueError(
                f"cannot remove {quantity} of '{name}'; only {current} in stock"
            )
        if name in self.items:
            self.items[name].quantity -= quantity

    def quantity(self, name: str) -> int:
        item = self.items.get(name)
        return item.quantity if item else 0

    def total_value(self) -> Decimal:
        total = sum(
            (Decimal(str(i.price)) * i.quantity for i in self.items.values()),
            start=Decimal("0"),
        )
        return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    def search(self, prefix: str) -> list[str]:
        """Return item names (sorted) whose name starts with `prefix`, case-insensitively."""
        prefix_lower = prefix.lower()
        return sorted(n for n in self.items if n.lower().startswith(prefix_lower))

    def low_stock(self) -> list[str]:
        return sorted(
            n
            for n, i in self.items.items()
            if i.quantity < (i.low_stock_threshold if i.low_stock_threshold is not None else self.low_stock_threshold)
        )

    def merge(self, other: "Inventory") -> None:
        """Merge `other` into this inventory, summing quantities.

        Raises ValueError if an item exists in both with a different price,
        before any changes are applied.
        """
        for name, item in other.items.items():
            existing = self.items.get(name)
            if existing is not None and existing.price != item.price:
                raise ValueError(
                    f"price conflict for '{name}': {existing.price} != {item.price}"
                )
        for name, item in other.items.items():
            existing = self.items.get(name)
            if existing is not None:
                existing.quantity += item.quantity
            else:
                self.items[name] = Item(
                    name, item.price, item.quantity, item.low_stock_threshold
                )

    def to_dict(self) -> dict:
        return {
            "items": {
                name: {
                    "name": item.name,
                    "price": item.price,
                    "quantity": item.quantity,
                    "low_stock_threshold": item.low_stock_threshold,
                }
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
                "low_stock_threshold",
            }:
                raise ValueError(f"invalid Item data for '{name}': {item_data!r}")
            items[name] = Item(**item_data)
        return cls(items=items, low_stock_threshold=data["low_stock_threshold"])

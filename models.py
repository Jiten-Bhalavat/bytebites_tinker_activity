# ByteBites Core Models
# Classes: Customer, MenuItem, Menu, Order


class MenuItem:
    """A single food item available for sale."""

    def __init__(self, name: str, price: float, category: str, popularity: int):
        self.name = name
        self.price = price
        self.category = category
        self.popularity = popularity  # 1 (lowest) to 5 (highest)

    def __str__(self) -> str:
        return f"{self.name} (${self.price:.2f}) [{self.category}] rating:{self.popularity}"

    def __repr__(self) -> str:
        return (
            f"MenuItem(name={self.name!r}, price={self.price}, "
            f"category={self.category!r}, popularity={self.popularity})"
        )


class Menu:
    """Manages the full collection of MenuItems."""

    def __init__(self):
        self.items: list[MenuItem] = []

    def add_item(self, item: MenuItem) -> None:
        self.items.append(item)

    def filter_by_category(self, category: str) -> list[MenuItem]:
        return [item for item in self.items if item.category == category]

    def sort_by_price(self, ascending: bool = True) -> list[MenuItem]:
        return sorted(self.items, key=lambda item: item.price, reverse=not ascending)

    def sort_by_popularity(self, ascending: bool = False) -> list[MenuItem]:
        return sorted(self.items, key=lambda item: item.popularity, reverse=not ascending)

    def __str__(self) -> str:
        lines = [str(item) for item in self.items]
        return "\n".join(lines)


class Order:
    """A single transaction grouping selected MenuItems."""

    def __init__(self):
        self.items: list[MenuItem] = []

    def add_item(self, item: MenuItem) -> None:
        self.items.append(item)

    def get_total(self) -> float:
        return sum(item.price for item in self.items)

    def __str__(self) -> str:
        if not self.items:
            return "Order: (empty)"
        item_lines = ", ".join(item.name for item in self.items)
        return f"Order: [{item_lines}] - Total: ${self.get_total():.2f}"


class Customer:
    """A user of the ByteBites app."""

    def __init__(self, name: str):
        self.name = name
        self.order_history: list[Order] = []

    def add_order(self, order: Order) -> None:
        self.order_history.append(order)

    def is_verified(self) -> bool:
        """A customer is verified if they have at least one past order."""
        return len(self.order_history) > 0

    def __str__(self) -> str:
        status = "verified" if self.is_verified() else "unverified"
        return f"Customer: {self.name} ({status}, {len(self.order_history)} orders)"

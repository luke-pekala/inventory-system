"""
models.py — Product, PerishableProduct, Inventory
Module C: OOP — Inventory Management System
"""

from dataclasses import dataclass, field
from datetime import date


# ── Product ───────────────────────────────────────────────────────────────────

@dataclass
class Product:
    """A standard shop product."""
    name: str
    price: float
    stock: int
    category: str = "general"

    def apply_discount(self, pct: float) -> "Product":
        """
        Apply a percentage discount to the product price in-place.

        Args:
            pct: Discount percentage (e.g. 10 for 10%).

        Returns:
            Self, so calls can be chained.
        """
        if not 0 <= pct <= 100:
            raise ValueError(f"Discount must be between 0 and 100, got {pct}")
        self.price = round(self.price * (1 - pct / 100), 2)
        return self

    def restock(self, amount: int) -> None:
        """Add units to stock."""
        if amount < 0:
            raise ValueError("Restock amount must be positive.")
        self.stock += amount

    def sell(self, amount: int) -> None:
        """Remove units from stock."""
        if amount < 0:
            raise ValueError("Sell amount must be positive.")
        if amount > self.stock:
            raise ValueError(f"Not enough stock. Available: {self.stock}")
        self.stock -= amount

    def __str__(self) -> str:
        return f"{self.name:<20} | £{self.price:>6.2f} | stock: {self.stock:>4} | [{self.category}]"


# ── PerishableProduct ─────────────────────────────────────────────────────────

@dataclass
class PerishableProduct(Product):
    """A product with an expiry date — inherits all Product behaviour."""
    expiry: date = field(default_factory=date.today)

    def is_expired(self) -> bool:
        """Return True if the product is past its expiry date."""
        return date.today() > self.expiry

    def days_until_expiry(self) -> int:
        """Return days remaining until expiry (negative if already expired)."""
        return (self.expiry - date.today()).days

    def __str__(self) -> str:
        base = super().__str__()
        expiry_str = self.expiry.strftime("%d %b %Y")
        status = " ⚠ EXPIRED" if self.is_expired() else f" (expires {expiry_str})"
        return base + status


# ── Inventory ─────────────────────────────────────────────────────────────────

class Inventory:
    """Container class managing a collection of Products."""

    def __init__(self) -> None:
        self._items: list[Product] = []

    # ── Mutations ─────────────────────────────────────────────────────────────

    def add(self, product: Product) -> None:
        """Add a product to the inventory."""
        self._items.append(product)

    def remove(self, name: str) -> bool:
        """
        Remove a product by name.

        Returns:
            True if removed, False if not found.
        """
        for i, p in enumerate(self._items):
            if p.name.lower() == name.lower():
                del self._items[i]
                return True
        return False

    def find(self, name: str) -> Product | None:
        """Find a product by name (case-insensitive)."""
        for p in self._items:
            if p.name.lower() == name.lower():
                return p
        return None

    # ── Queries ───────────────────────────────────────────────────────────────

    def by_category(self, cat: str) -> list[Product]:
        """Return all products in a given category."""
        return [p for p in self._items if p.category.lower() == cat.lower()]

    def total_value(self) -> float:
        """Total stock value across all products (price × stock)."""
        return round(sum(p.price * p.stock for p in self._items), 2)

    def low_stock(self, threshold: int = 5) -> list[Product]:
        """Return products with stock at or below threshold."""
        return [p for p in self._items if p.stock <= threshold]

    def expired_items(self) -> list[PerishableProduct]:
        """Return all expired perishable products."""
        return [
            p for p in self._items
            if isinstance(p, PerishableProduct) and p.is_expired()
        ]

    def categories(self) -> list[str]:
        """Return sorted list of unique categories."""
        return sorted(set(p.category for p in self._items))

    def apply_category_discount(self, cat: str, pct: float) -> int:
        """
        Apply a discount to all products in a category.

        Returns:
            Number of products discounted.
        """
        affected = self.by_category(cat)
        for p in affected:
            p.apply_discount(pct)
        return len(affected)

    # ── Display ───────────────────────────────────────────────────────────────

    def report(self) -> str:
        """Return a formatted stock report as a string."""
        if not self._items:
            return "Inventory is empty."

        lines = []
        lines.append("=" * 65)
        lines.append(" INVENTORY REPORT")
        lines.append("=" * 65)

        for cat in self.categories():
            lines.append(f"\n  [{cat.upper()}]")
            for p in self.by_category(cat):
                lines.append(f"    {p}")

        lines.append("\n" + "-" * 65)
        lines.append(f"  Total products  : {len(self._items)}")
        lines.append(f"  Total value     : £{self.total_value():,.2f}")

        low = self.low_stock()
        if low:
            lines.append(f"  Low stock items : {', '.join(p.name for p in low)}")

        expired = self.expired_items()
        if expired:
            lines.append(f"  Expired items   : {', '.join(p.name for p in expired)}")

        lines.append("=" * 65)
        return "\n".join(lines)

    def __len__(self) -> int:
        return len(self._items)

    def __repr__(self) -> str:
        return f"Inventory({len(self._items)} products, value=£{self.total_value():.2f})"

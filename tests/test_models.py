"""
tests/test_models.py — pytest tests for Module C
Run with: pytest
"""

from datetime import date, timedelta

import pytest

from models import Inventory, PerishableProduct, Product


# ── Product ───────────────────────────────────────────────────────────────────

def test_product_str():
    p = Product("Apple", 1.00, 10, "fruit")
    assert "Apple" in str(p)
    assert "1.00" in str(p)
    assert "10" in str(p)


def test_discount_applied():
    p = Product("Apple", 1.00, 10)
    p.apply_discount(10)
    assert p.price == 0.90


def test_discount_chaining():
    p = Product("Apple", 2.00, 5)
    result = p.apply_discount(50)
    assert result is p  # returns self
    assert p.price == 1.00


def test_discount_invalid_raises():
    p = Product("Apple", 1.00, 10)
    with pytest.raises(ValueError):
        p.apply_discount(110)


def test_restock_adds_stock():
    p = Product("Milk", 1.00, 10)
    p.restock(5)
    assert p.stock == 15


def test_restock_negative_raises():
    p = Product("Milk", 1.00, 10)
    with pytest.raises(ValueError):
        p.restock(-1)


def test_sell_reduces_stock():
    p = Product("Bread", 2.00, 10)
    p.sell(3)
    assert p.stock == 7


def test_sell_oversell_raises():
    p = Product("Bread", 2.00, 5)
    with pytest.raises(ValueError):
        p.sell(10)


def test_default_category():
    p = Product("Thing", 1.00, 1)
    assert p.category == "general"


# ── PerishableProduct ─────────────────────────────────────────────────────────

def test_perishable_is_product():
    p = PerishableProduct("Yoghurt", 1.50, 10, "dairy", date.today() + timedelta(days=3))
    assert isinstance(p, Product)


def test_not_expired():
    p = PerishableProduct("Yoghurt", 1.50, 10, "dairy", date.today() + timedelta(days=3))
    assert not p.is_expired()


def test_is_expired():
    p = PerishableProduct("Old Milk", 1.00, 5, "dairy", date.today() - timedelta(days=1))
    assert p.is_expired()


def test_days_until_expiry_positive():
    p = PerishableProduct("Cheese", 3.00, 8, "dairy", date.today() + timedelta(days=7))
    assert p.days_until_expiry() == 7


def test_days_until_expiry_negative():
    p = PerishableProduct("Old Cheese", 3.00, 8, "dairy", date.today() - timedelta(days=2))
    assert p.days_until_expiry() == -2


def test_expired_str_shows_warning():
    p = PerishableProduct("Old Cheese", 3.00, 8, "dairy", date.today() - timedelta(days=1))
    assert "EXPIRED" in str(p)


# ── Inventory ─────────────────────────────────────────────────────────────────

def test_inventory_total_value():
    inv = Inventory()
    inv.add(Product("Milk", 1.00, 5))
    inv.add(Product("Bread", 2.00, 3))
    assert inv.total_value() == 11.0


def test_inventory_len():
    inv = Inventory()
    inv.add(Product("A", 1.00, 1))
    inv.add(Product("B", 1.00, 1))
    assert len(inv) == 2


def test_by_category():
    inv = Inventory()
    inv.add(Product("Milk", 1.00, 5, "dairy"))
    inv.add(Product("Bread", 2.00, 3, "bakery"))
    inv.add(Product("Cheese", 3.00, 2, "dairy"))
    assert len(inv.by_category("dairy")) == 2


def test_find_product():
    inv = Inventory()
    inv.add(Product("Milk", 1.00, 5))
    assert inv.find("milk") is not None  # case-insensitive
    assert inv.find("Milk") is not None


def test_find_missing_returns_none():
    inv = Inventory()
    assert inv.find("Ghost") is None


def test_remove_product():
    inv = Inventory()
    inv.add(Product("Milk", 1.00, 5))
    assert inv.remove("Milk") is True
    assert len(inv) == 0


def test_remove_missing_returns_false():
    inv = Inventory()
    assert inv.remove("Ghost") is False


def test_low_stock():
    inv = Inventory()
    inv.add(Product("Rare", 1.00, 2))
    inv.add(Product("Plenty", 1.00, 50))
    low = inv.low_stock(threshold=5)
    assert len(low) == 1
    assert low[0].name == "Rare"


def test_expired_items():
    inv = Inventory()
    inv.add(PerishableProduct("Old", 1.00, 5, "dairy", date.today() - timedelta(days=1)))
    inv.add(PerishableProduct("Fresh", 1.00, 5, "dairy", date.today() + timedelta(days=5)))
    inv.add(Product("Normal", 1.00, 5))
    assert len(inv.expired_items()) == 1


def test_category_discount():
    inv = Inventory()
    inv.add(Product("Milk", 2.00, 5, "dairy"))
    inv.add(Product("Cheese", 4.00, 3, "dairy"))
    inv.add(Product("Bread", 3.00, 4, "bakery"))
    count = inv.apply_category_discount("dairy", 50)
    assert count == 2
    assert inv.find("Milk").price == 1.00
    assert inv.find("Cheese").price == 2.00
    assert inv.find("Bread").price == 3.00  # unchanged


def test_categories_sorted():
    inv = Inventory()
    inv.add(Product("Z", 1.00, 1, "zoo"))
    inv.add(Product("A", 1.00, 1, "aquarium"))
    cats = inv.categories()
    assert cats == sorted(cats)


def test_report_contains_product_name():
    inv = Inventory()
    inv.add(Product("Milk", 1.00, 5, "dairy"))
    assert "Milk" in inv.report()


def test_empty_inventory_report():
    inv = Inventory()
    assert "empty" in inv.report().lower()

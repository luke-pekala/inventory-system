# Module C — Inventory Management System

**Phase 1 · Python Fundamentals · Weeks 5–6**

A terminal inventory manager using class inheritance, dataclasses, dunder methods, and generator expressions. Models `Product` and `PerishableProduct` with full discount, restock, sell, and reporting logic.

---

## Project structure

```
module-c/
├── models.py           # Product, PerishableProduct, Inventory
├── cli.py              # menu loop + user interaction
├── tests/
│   └── test_models.py
└── README.md
```

---

## Setup

```bash
cd phase1/module-c
# No external packages — stdlib only (dataclasses, datetime, abc)
```

---

## Usage

### Interactive menu
```bash
python cli.py
```

### Demo mode — preloads 8 sample products
```bash
python cli.py --demo
```

---

## Menu options

| Option | Action |
|--------|--------|
| 1 | View full stock report |
| 2 | Add product (standard or perishable) |
| 3 | Restock a product |
| 4 | Sell units |
| 5 | Apply category discount |
| 6 | Remove product |
| q | Quit |

---

## Example output

```
==================================================================
 INVENTORY REPORT
==================================================================

  [BAKERY]
    Sourdough Loaf       | £  3.00 | stock:    4 | [bakery]
    Croissant            | £  1.50 | stock:   12 | [bakery]

  [CHILLED]
    Fresh Pasta          | £  3.50 | stock:    8 | [chilled] ⚠ EXPIRED

  [DAIRY]
    Cheddar Cheese       | £  4.50 | stock:   20 | [dairy]
    Greek Yoghurt        | £  2.20 | stock:   15 | [dairy] (expires 23 Apr 2026)
    Whole Milk           | £  1.20 | stock:   50 | [dairy]

  [DRINKS]
    Orange Juice         | £  2.80 | stock:    3 | [drinks]
    Sparkling Water      | £  0.90 | stock:   30 | [drinks]

------------------------------------------------------------------
  Total products  : 8
  Total value     : £299.90
  Low stock items : Sourdough Loaf, Orange Juice
  Expired items   : Fresh Pasta
==================================================================
```

---

## Run tests

```bash
pytest
pytest -v
```

---

## OOP concepts used

| Concept | Where |
|---------|-------|
| `@dataclass` | Auto-generates `__init__`, `__repr__`, `__eq__` on `Product` |
| Inheritance | `PerishableProduct` extends `Product` |
| `field()` | Controls default `expiry` on `PerishableProduct` |
| Dunder methods | `__str__`, `__len__`, `__repr__` on `Product` and `Inventory` |
| Generator expression | `sum(p.price * p.stock for p in self._items)` in `total_value()` |
| Type hints | Throughout — enables Cursor autocomplete |
| List comprehensions | `by_category()`, `low_stock()`, `expired_items()` |

---

## Skills demonstrated

`classes` `inheritance` `@dataclass` `dunder methods` `generators` `type hints` `pytest`

---

## Portfolio entry

**Inventory System — Python OOP**

A terminal inventory manager using class inheritance, dataclasses, dunder methods, and generator expressions. Models `Product` and `PerishableProduct` with full discount and reporting logic. Built as Module C of a 26-app Python learning roadmap.

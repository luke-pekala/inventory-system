"""
cli.py — CLI menu loop for the inventory system
Module C: OOP

Usage:
    python cli.py
    python cli.py --demo
"""

import argparse
from datetime import date, timedelta

from models import Inventory, PerishableProduct, Product


# ── Demo data ─────────────────────────────────────────────────────────────────

def load_demo(inv: Inventory) -> None:
    """Populate inventory with 8 sample products."""
    inv.add(Product("Cheddar Cheese",   4.50, 20,  "dairy"))
    inv.add(Product("Whole Milk",       1.20, 50,  "dairy"))
    inv.add(Product("Sourdough Loaf",   3.00,  4,  "bakery"))   # low stock
    inv.add(Product("Croissant",        1.50, 12,  "bakery"))
    inv.add(Product("Orange Juice",     2.80,  3,  "drinks"))   # low stock
    inv.add(Product("Sparkling Water",  0.90, 30,  "drinks"))
    inv.add(PerishableProduct(
        name="Greek Yoghurt", price=2.20, stock=15, category="dairy",
        expiry=date.today() + timedelta(days=5)
    ))
    inv.add(PerishableProduct(
        name="Fresh Pasta", price=3.50, stock=8, category="chilled",
        expiry=date.today() - timedelta(days=1)   # already expired
    ))


# ── Input helpers ─────────────────────────────────────────────────────────────

def prompt(msg: str) -> str:
    return input(f"  {msg}: ").strip()


def prompt_float(msg: str) -> float:
    while True:
        try:
            return float(prompt(msg))
        except ValueError:
            print("  ✗ Please enter a number.")


def prompt_int(msg: str) -> int:
    while True:
        try:
            return int(prompt(msg))
        except ValueError:
            print("  ✗ Please enter a whole number.")


def prompt_date(msg: str) -> date:
    while True:
        raw = prompt(f"{msg} (YYYY-MM-DD)")
        try:
            return date.fromisoformat(raw)
        except ValueError:
            print("  ✗ Invalid date format. Use YYYY-MM-DD.")


# ── Menu actions ──────────────────────────────────────────────────────────────

def action_add(inv: Inventory) -> None:
    print("\n  — Add product —")
    name     = prompt("Name")
    price    = prompt_float("Price (£)")
    stock    = prompt_int("Stock quantity")
    category = prompt("Category (e.g. dairy, bakery)") or "general"
    perishable = prompt("Perishable? (y/n)").lower() == "y"

    if perishable:
        expiry = prompt_date("Expiry date")
        inv.add(PerishableProduct(name, price, stock, category, expiry))
    else:
        inv.add(Product(name, price, stock, category))

    print(f"  ✓ '{name}' added.")


def action_restock(inv: Inventory) -> None:
    print("\n  — Restock product —")
    name = prompt("Product name")
    p = inv.find(name)
    if not p:
        print(f"  ✗ '{name}' not found.")
        return
    amount = prompt_int("Units to add")
    p.restock(amount)
    print(f"  ✓ {p.name} restocked. New stock: {p.stock}")


def action_sell(inv: Inventory) -> None:
    print("\n  — Sell product —")
    name = prompt("Product name")
    p = inv.find(name)
    if not p:
        print(f"  ✗ '{name}' not found.")
        return
    amount = prompt_int("Units to sell")
    try:
        p.sell(amount)
        print(f"  ✓ Sold {amount}x {p.name}. Remaining: {p.stock}")
    except ValueError as e:
        print(f"  ✗ {e}")


def action_discount(inv: Inventory) -> None:
    print("\n  — Apply category discount —")
    print(f"  Categories: {', '.join(inv.categories()) or 'none'}")
    cat = prompt("Category")
    pct = prompt_float("Discount %")
    count = inv.apply_category_discount(cat, pct)
    if count:
        print(f"  ✓ {pct}% discount applied to {count} product(s) in '{cat}'.")
    else:
        print(f"  ✗ No products found in category '{cat}'.")


def action_remove(inv: Inventory) -> None:
    print("\n  — Remove product —")
    name = prompt("Product name")
    if inv.remove(name):
        print(f"  ✓ '{name}' removed.")
    else:
        print(f"  ✗ '{name}' not found.")


def action_report(inv: Inventory) -> None:
    print()
    print(inv.report())


# ── Main menu loop ────────────────────────────────────────────────────────────

MENU = """
╔══════════════════════════════════╗
║     INVENTORY MANAGER  v1.0      ║
╠══════════════════════════════════╣
║  1  View stock report            ║
║  2  Add product                  ║
║  3  Restock product              ║
║  4  Sell product                 ║
║  5  Apply category discount      ║
║  6  Remove product               ║
║  q  Quit                         ║
╚══════════════════════════════════╝
"""

ACTIONS = {
    "1": action_report,
    "2": action_add,
    "3": action_restock,
    "4": action_sell,
    "5": action_discount,
    "6": action_remove,
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Terminal inventory management system.")
    parser.add_argument(
        "--demo", action="store_true",
        help="Pre-load 8 sample products for a quick tour."
    )
    args = parser.parse_args()

    inv = Inventory()

    if args.demo:
        load_demo(inv)
        print(f"\n  ✓ Demo mode: {len(inv)} products loaded.")

    while True:
        print(MENU)
        choice = input("  Choose an option: ").strip().lower()

        if choice == "q":
            print("\n  Goodbye.\n")
            break
        elif choice in ACTIONS:
            ACTIONS[choice](inv)
        else:
            print("  ✗ Invalid option. Try again.")


if __name__ == "__main__":
    main()

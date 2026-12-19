# Name        : Dommat Abhijay
# Roll Number : RU-25-10435
# Section     : 3-J
# Unit        : 2 - Python Collections, Modules & Functions
# Question    : 2.1 - Modular Retail Inventory & Billing System (helper module)

"""Helper module for the billing system: inventory, discount and GST logic."""

GST_RATE = 0.18

# Inventory as nested dictionaries -> code: {name, price, stock, category}
INVENTORY = {
    "P101": {"name": "Notebook (200 pg)", "price": 60.0,   "stock": 50, "category": "Stationery"},
    "P102": {"name": "Gel Pen (pack of 5)", "price": 45.0, "stock": 80, "category": "Stationery"},
    "P201": {"name": "Basmati Rice 5kg", "price": 520.0,   "stock": 20, "category": "Grocery"},
    "P202": {"name": "Sunflower Oil 1L", "price": 165.0,   "stock": 35, "category": "Grocery"},
    "P301": {"name": "USB Flash Drive 64GB", "price": 599.0, "stock": 15, "category": "Electronics"},
    "P302": {"name": "Wireless Mouse", "price": 849.0,     "stock": 10, "category": "Electronics"},
    "P401": {"name": "Cotton T-Shirt", "price": 399.0,     "stock": 25, "category": "Apparel"},
}

PROMO_CATEGORIES = {"Stationery", "Grocery"}   # categories on promotion
PROMO_ITEMS = {"P302", "P401"}                 # individual items on promotion


def show_inventory(inventory):
    print(f"{'Code':<6}{'Item':<24}{'Category':<13}{'Price':>9}{'Stock':>7}")
    print("-" * 59)
    for code, info in inventory.items():
        print(f"{code:<6}{info['name']:<24}{info['category']:<13}{info['price']:>9.2f}{info['stock']:>7}")


def add_to_cart(cart, inventory, code, qty):
    """Add an item to the cart (a list of dicts). Returns (ok, message)."""
    code = code.upper()
    if code not in inventory:
        return False, f"Item code '{code}' not found."
    if qty <= 0:
        return False, "Quantity must be positive."
    if qty > inventory[code]["stock"]:
        return False, f"Only {inventory[code]['stock']} units of {inventory[code]['name']} in stock."
    inventory[code]["stock"] -= qty
    cart.append({"code": code, "name": inventory[code]["name"], "price": inventory[code]["price"],
                 "qty": qty, "category": inventory[code]["category"]})
    return True, f"Added {qty} x {inventory[code]['name']}."


def tiered_discount_rate(subtotal):
    """Tiered discount: 15% >= 5000, 10% >= 3000, 5% >= 1500, otherwise 0."""
    if subtotal >= 5000:
        return 0.15
    elif subtotal >= 3000:
        return 0.10
    elif subtotal >= 1500:
        return 0.05
    return 0.0


def category_analysis(cart):
    """Use set operations on purchased categories and promotional items."""
    purchased_categories = {item["category"] for item in cart}
    purchased_codes = {item["code"] for item in cart}
    return {
        "purchased": purchased_categories,
        "promo_hit": purchased_categories & PROMO_CATEGORIES,
        "not_on_promo": purchased_categories - PROMO_CATEGORIES,
        "promo_missed": PROMO_CATEGORIES - purchased_categories,
        "promo_items_bought": purchased_codes & PROMO_ITEMS,
    }

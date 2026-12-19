# Name        : Dommat Abhijay
# Roll Number : RU-25-10435
# Section     : 3-J
# Unit        : 2 - Python Collections, Modules & Functions
# Question    : 2.1 - Modular Retail Inventory & Billing System (main driver)

"""Main driver: imports the custom module billing_utils plus math and datetime."""

import math
import datetime

import billing_utils as bu


def print_invoice(cart):
    subtotal = sum(i["price"] * i["qty"] for i in cart)
    rate = bu.tiered_discount_rate(subtotal)
    discount = subtotal * rate
    taxable = subtotal - discount
    gst = taxable * bu.GST_RATE
    grand = taxable + gst
    rounded = math.ceil(grand)             # bill rounded up to next rupee
    now = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    print("\n" + "=" * 64)
    print(f"{'RETAIL STORE - TAX INVOICE':^64}")
    print(f"Date/Time: {now}")
    print("=" * 64)
    print(f"{'Code':<6}{'Item':<24}{'Qty':>4}{'Rate':>10}{'Amount':>12}")
    print("-" * 64)
    for i in cart:
        print(f"{i['code']:<6}{i['name']:<24}{i['qty']:>4}{i['price']:>10.2f}{i['price'] * i['qty']:>12.2f}")
    print("-" * 64)
    print(f"{'Subtotal':<44}{subtotal:>20.2f}")
    print(f"{f'Discount ({rate * 100:.0f}%)':<44}{-discount:>20.2f}")
    print(f"{f'GST ({bu.GST_RATE * 100:.0f}%)':<44}{gst:>20.2f}")
    print(f"{'Round off':<44}{rounded - grand:>20.2f}")
    print("=" * 64)
    print(f"{'GRAND TOTAL (Rs.)':<44}{rounded:>20.2f}")
    print("=" * 64)

    info = bu.category_analysis(cart)
    print("Categories purchased        :", sorted(info["purchased"]))
    print("Categories on promotion     :", sorted(info["promo_hit"]) or "None")
    print("Promo categories not bought :", sorted(info["promo_missed"]) or "None")
    print("Promotional items bought    :", sorted(info["promo_items_bought"]) or "None")
    print("Thank you for shopping with us!")


def main():
    inventory = bu.INVENTORY
    cart = []
    print("Welcome! Available items:\n")
    bu.show_inventory(inventory)

    print("\nEnter item code and quantity. Type 'done' as the code to checkout.")
    while True:
        code = input("\nItem code (or 'done'): ").strip()
        if code.lower() == "done":
            break
        try:
            qty = int(input("Quantity: "))
        except ValueError:
            print("  Quantity must be a whole number.")
            continue
        ok, msg = bu.add_to_cart(cart, inventory, code, qty)
        print("  " + msg)

    if not cart:
        print("Cart is empty. No invoice generated.")
        return
    print_invoice(cart)


if __name__ == "__main__":
    main()

import csv
import os
from datetime import datetime

from menu import Menu
from order import Order
from billing import Billing


class Restaurant:
    """Manage restaurant operations and order history."""

    def __init__(self):
        self.menu = Menu()
        self.current_order = None
        self.filename = "data/orders.csv"
        self.setup_file()

    def setup_file(self):
        """Create the order history file if empty or missing."""
        if (not os.path.exists(self.filename)
                or os.path.getsize(self.filename) == 0):

            with open(self.filename, "w", newline="",
                      encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "order_id",
                    "date_time",
                    "items",
                    "payment_method",
                    "total"
                ])

    def create_order(self):
        """Create a new customer order."""
        if self.current_order and self.current_order.items:
            print("Please finish the current order first.")
            return

        self.current_order = Order(self.menu)
        print("New order created successfully.")

    def generate_order_id(self):
        """Generate the next available order ID."""
        last_id = 1000

        with open(self.filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                last_id = max(last_id, int(row["order_id"]))

        return last_id + 1

    def save_order(self, billing):
        """Save a completed order to the CSV file."""
        order_id = self.generate_order_id()

        items = []

        for item in billing.order.items.values():
            items.append(
                f"{item['name']} x {item['quantity']}"
            )

        item_details = " | ".join(items)

        with open(self.filename, "a", newline="",
                  encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow([
                order_id,
                billing.date_time,
                item_details,
                billing.payment_method,
                billing.calculate_bill()
            ])

        print(f"Order ID: {order_id}")
        print("Order saved successfully.")

    def checkout_order(self):
        """Complete and save the current order."""
        if self.current_order is None:
            print("No active order.")
            return

        billing = Billing(self.current_order)

        if billing.checkout():
            try:
                self.save_order(billing)
                self.current_order = None

            except (OSError, ValueError, KeyError):
                print("Error saving order. Check orders.csv.")

    def view_order_history(self):
        """Display previously completed orders."""
        print("\n" + "=" * 65)
        print("KFC KERALA - ORDER HISTORY".center(65))
        print("=" * 65)

        try:
            with open(self.filename, "r",
                      encoding="utf-8") as file:
                reader = csv.DictReader(file)
                found = False

                for row in reader:
                    found = True

                    print(f"Order ID: {row['order_id']}")
                    print(f"Date: {row['date_time']}")
                    print(f"Items: {row['items']}")
                    print(f"Payment: {row['payment_method']}")
                    print(f"Total: INR {row['total']}")
                    print("-" * 65)

                if not found:
                    print("No previous orders found.")

        except (OSError, KeyError):
            print("Unable to read order history.")

    def daily_sales(self):
        """Calculate total sales for the current day."""
        today = datetime.now().strftime("%d-%m-%Y")
        total_sales = 0
        order_count = 0

        try:
            with open(self.filename, "r",
                      encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    if row["date_time"].startswith(today):
                        total_sales += float(row["total"])
                        order_count += 1

            print("\n" + "=" * 50)
            print("KFC KERALA - DAILY SALES".center(50))
            print("=" * 50)
            print(f"Date: {today}")
            print(f"Total Orders: {order_count}")
            print(f"Total Sales: INR {total_sales:.2f}")
            print("=" * 50)

        except (OSError, ValueError, KeyError):
            print("Unable to calculate daily sales.")


if __name__ == "__main__":
    restaurant = Restaurant()

    restaurant.create_order()

    restaurant.current_order.add_item("101", 2)
    restaurant.current_order.add_item("401", 1)
    restaurant.current_order.add_item("501", 2)

    restaurant.checkout_order()
    restaurant.view_order_history()
    restaurant.daily_sales()
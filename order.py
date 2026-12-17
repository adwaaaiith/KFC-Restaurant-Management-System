from menu import Menu


class Order:
    """Manage a customer's food order."""

    def __init__(self, menu):
        self.menu = menu
        self.items = {}

    def add_item(self, item_id, quantity):
        """Add a food item to the order."""
        item = self.menu.find_item(item_id)

        if item is None:
            print("Invalid item ID.")
            return

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        if item_id in self.items:
            self.items[item_id]["quantity"] += quantity
        else:
            self.items[item_id] = {
                "name": item["name"],
                "price": item["price"],
                "quantity": quantity
            }

        print(f"{quantity} x {item['name']} added successfully.")

    def remove_item(self, item_id):
        """Remove a food item from the order."""
        if item_id in self.items:
            item = self.items.pop(item_id)
            print(f"{item['name']} removed successfully.")
        else:
            print("Item not found in the order.")

    def calculate_total(self):
        """Calculate the total price of the order."""
        total = 0

        for item in self.items.values():
            total += item["price"] * item["quantity"]

        return total

    def display_order(self):
        """Display the current customer order."""
        if not self.items:
            print("Your order is empty.")
            return

        print("\n" + "=" * 60)
        print("KFC KERALA - CURRENT ORDER".center(60))
        print("=" * 60)
        print(f"{'Item Name':<30}{'Qty':<10}{'Amount (INR)':>20}")
        print("-" * 60)

        for item in self.items.values():
            amount = item["price"] * item["quantity"]

            print(
                f"{item['name']:<30}"
                f"{item['quantity']:<10}"
                f"{amount:>20.2f}"
            )

        print("-" * 60)
        print(f"Total Amount: INR {self.calculate_total():.2f}")
        print("=" * 60)


if __name__ == "__main__":
    menu = Menu()
    order = Order(menu)

    order.add_item("101", 2)
    order.add_item("401", 1)
    order.add_item("501", 2)

    order.display_order()
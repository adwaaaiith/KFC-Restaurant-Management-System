from datetime import datetime

from menu import Menu
from order import Order


class Billing:
    """Manage billing and receipt generation."""

    def __init__(self, order):
        self.order = order
        self.payment_method = None
        self.date_time = None

    def calculate_bill(self):
        """Calculate the final bill amount."""
        return self.order.calculate_total()

    def select_payment(self):
        """Allow the cashier to select a payment method."""
        print("\nSelect Payment Method")
        print("1. Cash")
        print("2. UPI")
        print("3. Card")

        while True:
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.payment_method = "Cash"
                break

            elif choice == "2":
                self.payment_method = "UPI"
                break

            elif choice == "3":
                self.payment_method = "Card"
                break

            else:
                print("Invalid choice. Please enter 1, 2 or 3.")

    def generate_receipt(self):
        """Display the customer receipt."""
        if not self.payment_method or not self.date_time:
            print("Please complete checkout first.")
            return

        print("\n" + "=" * 60)
        print("KFC KERALA".center(60))
        print("Kochi, Kerala, India".center(60))
        print("CUSTOMER RECEIPT".center(60))
        print("=" * 60)

        print(f"Date and Time: {self.date_time}")
        print(f"Payment Method: {self.payment_method}")

        print("-" * 60)
        print(f"{'Item Name':<30}{'Qty':<10}{'Amount (INR)':>20}")
        print("-" * 60)

        for item in self.order.items.values():
            amount = item["price"] * item["quantity"]

            print(
                f"{item['name']:<30}"
                f"{item['quantity']:<10}"
                f"{amount:>20.2f}"
            )

        print("-" * 60)
        print(f"GRAND TOTAL: INR {self.calculate_bill():.2f}")
        print("=" * 60)
        print("Thank you for visiting KFC Kerala!".center(60))
        print("Have a great day!".center(60))
        print("=" * 60)

    def checkout(self):
        """Complete the checkout process."""
        if not self.order.items:
            print("Cannot checkout an empty order.")
            return False

        self.select_payment()

        self.date_time = datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        )

        self.generate_receipt()
        return True


if __name__ == "__main__":
    menu = Menu()
    order = Order(menu)

    order.add_item("101", 2)
    order.add_item("401", 1)
    order.add_item("501", 2)

    billing = Billing(order)
    billing.checkout()
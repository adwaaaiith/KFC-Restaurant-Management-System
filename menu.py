import csv


class Menu:
    """Manage food items in the KFC Kerala menu."""

    def __init__(self):
        self.items = {}
        self.load_menu()

    def load_menu(self):
        """Load food items from the CSV file."""
        try:
            with open("data/menu.csv", "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    item_id = row["item_id"]

                    self.items[item_id] = {
                        "name": row["item_name"],
                        "category": row["category"],
                        "price": int(row["price"])
                    }

        except FileNotFoundError:
            print("Error: Menu file not found.")

        except (ValueError, KeyError):
            print("Error: Invalid menu data.")

    def display_menu(self):
        """Display all available food items."""
        print("\n" + "=" * 60)
        print("KFC KERALA - FOOD MENU".center(60))
        print("=" * 60)
        print(f"{'ID':<8}{'Item Name':<30}{'Category':<12}{'Price':>10}")
        print("-" * 60)

        for item_id, item in self.items.items():
            print(
                f"{item_id:<8}"
                f"{item['name']:<30}"
                f"{item['category']:<12}"
                f"{item['price']:>10}"
            )

        print("=" * 60)
        print(" Prices are listed in INR.")

    def find_item(self, item_id):
        """Find a food item using its ID."""
        return self.items.get(item_id)

    def get_price(self, item_id):
        """Return the price of a food item."""
        item = self.find_item(item_id)

        if item:
            return item["price"]

        return None


if __name__ == "__main__":
    menu = Menu()
    menu.display_menu()
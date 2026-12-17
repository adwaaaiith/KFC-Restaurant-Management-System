from restaurant import Restaurant


def display_main_menu():
    """Display the main restaurant management menu."""
    print("\n" + "=" * 55)
    print("KFC KERALA".center(55))
    print("Kochi, Kerala, India".center(55))
    print("RESTAURANT MANAGEMENT SYSTEM".center(55))
    print("=" * 55)

    print("1. Display Food Menu")
    print("2. Create New Order")
    print("3. Add Food Items")
    print("4. Remove Food Items")
    print("5. View Current Order")
    print("6. Checkout and Generate Bill")
    print("7. View Order History")
    print("8. View Daily Sales")
    print("9. Exit")

    print("=" * 55)


def main():
    """Run the restaurant management system."""
    restaurant = Restaurant()

    print("\nWelcome to KFC Kerala!")

    while True:
        display_main_menu()

        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            restaurant.menu.display_menu()

        elif choice == "2":
            restaurant.create_order()

        elif choice == "3":
            if restaurant.current_order is None:
                print("Please create an order first.")
                continue

            restaurant.menu.display_menu()

            item_id = input("Enter item ID: ").strip()

            try:
                quantity = int(input("Enter quantity: "))

                restaurant.current_order.add_item(
                    item_id, quantity
                )

            except ValueError:
                print("Invalid quantity. Enter a whole number.")

        elif choice == "4":
            if restaurant.current_order is None:
                print("No active order.")
                continue

            restaurant.current_order.display_order()

            item_id = input("Enter item ID to remove: ").strip()

            restaurant.current_order.remove_item(item_id)

        elif choice == "5":
            if restaurant.current_order is None:
                print("No active order.")
            else:
                restaurant.current_order.display_order()

        elif choice == "6":
            restaurant.checkout_order()

        elif choice == "7":
            restaurant.view_order_history()

        elif choice == "8":
            restaurant.daily_sales()

        elif choice == "9":
            if (restaurant.current_order is not None
                    and restaurant.current_order.items):

                confirm = input(
                    "Discard current order and exit? (yes/no): "
                ).strip().lower()

                if confirm != "yes":
                    continue

            print("\nThank you for using KFC Kerala!")
            print("System closed successfully.")
            break

        else:
            print("Invalid choice. Please enter 1 to 9.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
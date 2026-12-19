
from inventory_manager import InventoryManager  # Import InventoryManager class


def menu():
    # Display menu options
    print("\nInventory Management System")
    print("1. Add Product")
    print("2. View Products")
    print("3. Update Stock")
    print("4. Generate Bill")
    print("5. Exit")


def main():
    manager = InventoryManager()  # Create InventoryManager object

    while True:
        menu()  # Display menu

        choice = input("Enter choice: ")

        if choice == "1":
            manager.add_product()  # Add a new product

        elif choice == "2":
            manager.view_products()  # Display all products

        elif choice == "3":
            manager.update_stock()  # Update product stock

        elif choice == "4":
            manager.billing()  # Generate bill

        elif choice == "5":
            print("Thank you for using Inventory Management System!")
            break  # Exit the while loop

        else:
            print("Invalid choice! Please enter a number between 1 and 5.")


# Start the program
if __name__ == "__main__":
    main()

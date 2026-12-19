
from file_handler import load_data, save_data  # Import functions from file_handler.py


class InventoryManager:

    def __init__(self):
        self.products = load_data()  # Load product data from JSON file

    def add_product(self):
        try:
            pid = int(input("Enter product ID: "))

            for p in self.products:
                if p['id'] == pid:
                    print("Product ID already exists. Please enter a unique ID.")
                    return

            name = input("Enter product name: ")
            price = float(input("Enter product price: "))
            quantity = int(input("Enter product quantity: "))

            if price < 0 or quantity < 0:
                print("Price and quantity cannot be negative.")
                return

            self.products.append({
                'id': pid,
                'name': name,
                'price': price,
                'quantity': quantity
            })

            save_data(self.products)
            print("Product added successfully.")

        except ValueError:
            print("Invalid input. Please enter valid data types for ID, price, and quantity.")

    def view_products(self):
        if not self.products:
            print("No products available.")
            return

        print("\nProduct List:")

        for p in self.products:
            print(f"ID: {p['id']}, Name: {p['name']}, Price: {p['price']}, Stock: {p['quantity']}")

    def update_stock(self):
        try:
            pid = int(input("Enter product ID to update stock: "))

            for p in self.products:
                if p['id'] == pid:

                    print('\n1. Add Stock')
                    print('2. Set Stock')

                    choice = input('Enter choice: ')
                    quantity = int(input("Enter quantity: "))

                    if quantity < 0:
                        print("Quantity cannot be negative.")
                        return

                    if choice == '1':
                        p['quantity'] += quantity

                    elif choice == '2':
                        p['quantity'] = quantity

                    else:
                        print("Invalid choice. Select 1 or 2.")
                        return

                    save_data(self.products)
                    print(f'Stock updated successfully. New stock: {p["quantity"]}.')
                    return

            print("Product not found.")

        except ValueError:
            print("Invalid input. Please enter valid data.")

    def billing(self):
        cart = []
        total = 0

        while True:
            try:
                pid = int(input("Enter product ID to add to cart (or 0 to finish): "))

                if pid == 0:
                    break

                product = next(
                    (p for p in self.products if p['id'] == pid), None
                )

                if not product:
                    print("Product not found. Please enter a valid product ID.")
                    continue

                quantity = int(input("Enter quantity: "))

                if quantity <= 0:
                    print("Quantity must be greater than zero.")
                    continue

                if quantity > product['quantity']:
                    print("Insufficient stock.")
                    continue

                cost = quantity * product['price']
                total += cost

                product['quantity'] -= quantity

                cart.append({
                    'id': product['id'],
                    'name': product['name'],
                    'price': product['price'],
                    'quantity': quantity,
                    'cost': cost
                })

            except ValueError:
                print("Invalid input. Please enter a valid number.")

        save_data(self.products)

        print("\nBill Summary:")

        for item in cart:
            print(
                f"ID: {item['id']}, Name: {item['name']}, "
                f"Price: {item['price']}, Quantity: {item['quantity']}, "
                f"Cost: {item['cost']}"
            )

        gst = total * 0.18
        final_total = total + gst

        print(f"\nSubtotal: {total}")
        print(f"GST (18%): {gst:.2f}")
        print(f"Final Total: {final_total:.2f}")

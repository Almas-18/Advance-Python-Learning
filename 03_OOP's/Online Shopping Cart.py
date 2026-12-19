
# Custom Exception
class ProductNotFoundError(Exception):
    pass


# Product Class
class Product:

    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.price = price


# Shopping Cart Class
class ShoppingCart:

    def __init__(self):
        self.__items = []

    # Add Product
    def add_product(self, product):
        self.__items.append(product)
        print("Product Added Successfully")

    # Remove Product
    def remove_product(self, pid):

        for p in self.__items:

            if p.pid == pid:
                self.__items.remove(p)
                print("Product Removed Successfully")
                return

        raise ProductNotFoundError("Product Not Found in Cart")

    # Calculate Total Bill
    def calculate_bill(self):

        total = 0

        for p in self.__items:
            total += p.price

        return total

    # Display Cart
    def display_cart(self):

        print("\nShopping Cart Details:")

        for p in self.__items:
            print(p.pid, p.name, p.price)

        print("Total Amount:", self.calculate_bill())


# Main Program

cart = ShoppingCart()

p1 = Product(101, "Laptop", 50000)
p2 = Product(102, "Mouse", 500)
p3 = Product(103, "Keyboard", 1000)

cart.add_product(p1)
cart.add_product(p2)
cart.add_product(p3)

try:
    cart.remove_product(102)
    cart.remove_product(105)

except ProductNotFoundError as e:
    print("Error:", e)

cart.display_cart()


import json

FILE = 'products.json'


# Load Products
def load_products():
    try:
        with open(FILE, 'r') as f:
            return json.load(f)

    except FileNotFoundError:
        return []


# Save Products
def save_products(products):
    with open(FILE, 'w') as f:
        json.dump(products, f, indent=4)


# Add Product
def add_products(pid, pname, price, quantity):
    products = load_products()

    product = {
        'id': pid,
        'name': pname,
        'price': price,
        'quantity': quantity
    }

    products.append(product)
    save_products(products)

    print('Product added successfully')


# Display Products
def display_products():
    products = load_products()

    if not products:
        print('No products found')
        return

    for p in products:
        print(p)


# Search Product
def search_products(pid):
    products = load_products()

    for p in products:
        if p['id'] == pid:
            print('Product found:', p)
            return

    print('Product not found')


# Update Quantity
def update_quantity(pid, quantity):
    products = load_products()

    for p in products:
        if p['id'] == pid:
            p['quantity'] = quantity

            save_products(products)
            print('Quantity updated successfully')
            return

    print('Product not found')

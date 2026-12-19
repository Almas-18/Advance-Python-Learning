
import product

while True:

    print("\n1. Add Product")
    print("2. Display Products")
    print("3. Search Product")
    print("4. Update Quantity")
    print("5. Exit")

    choice = input('Enter choice: ')

    if choice == '1':

        pid = input("Enter Product ID: ")
        name = input("Enter Product Name: ")
        price = float(input("Enter Price: "))
        quantity = int(input("Enter Quantity: "))

        product.add_products(pid, name, price, quantity)

    elif choice == '2':

        product.display_products()

    elif choice == '3':

        pid = input('Enter Product ID: ')
        product.search_products(pid)

    elif choice == '4':

        pid = input('Enter Product ID: ')
        quantity = int(input('Enter new quantity: '))

        product.update_quantity(pid, quantity)

    elif choice == '5':

        print('Thank you')
        break

    else:
        print('Invalid choice')

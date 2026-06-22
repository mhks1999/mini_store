"""CLI entry point for the Mini Store Management System."""

from core.store import StoreManager
from core.cart import CartManager
from core.customer_manager import CustomerManager
from data.history_logger import HistoryLogger


def manager_menu(store, history):
    """Manager operations menu."""

    while True:

        print("\nManager Menu")
        print("1 Add Product")
        print("2 View Products")
        print("3 View Sales")
        print("4 Back")

        choice = input("Select: ")

        if choice == "1":

            name = input("Product name: ")
            price = float(input("Price: "))
            stock = int(input("Stock: "))
            category = input("Category: ")

            store.add_product(name, price, stock, category)

            print("Product added")

        elif choice == "2":

            # Display all products
            for p in store.products:
                print(p.name, p.price, p.stock, p.category)

        elif choice == "3":

            # Show all sales history
            history_data = history.repo.load()

            for sale in history_data:

                print("\nCustomer:", sale["customer_username"])
                print("Date:", sale["date"])

                for item in sale["items"]:
                    print(item["name"], "x", item["quantity"])

                print("Total:", sale["total_amount"])

        elif choice == "4":
            break


def customer_menu(store, history, username):
    """Customer shopping menu."""

    cart = CartManager(store, username)

    while True:

        print("\nCustomer Menu")
        print("1 View Products")
        print("2 Add to Cart")
        print("3 Remove from Cart")
        print("4 View Total")
        print("5 Checkout")
        print("6 My Orders")
        print("7 Back")

        choice = input("Select: ")

        if choice == "1":

            # Show available products
            for p in store.products:
                print(p.name, p.price, p.stock)

        elif choice == "2":

            name = input("Product name: ")
            qty = int(input("Quantity: "))

            print(cart.add_item(name, qty))

        elif choice == "3":

            name = input("Product name: ")

            print(cart.remove_item(name))

        elif choice == "4":

            print("Total:", cart.get_total())

        elif choice == "5":

            # Complete purchase
            record = cart.checkout()

            if record:

                history.log_sale(record)

                print("Checkout successful")

            else:
                print("Cart empty")

        elif choice == "6":

            # Show customer orders
            orders = history.get_customer_history(username)

            if not orders:
                print("No orders")

            for o in orders:

                print("\nDate:", o["date"])

                for item in o["items"]:
                    print(item["name"], "x", item["quantity"])

                print("Total:", o["total_amount"])

        elif choice == "7":
            break


def main():
    """Start the store application."""

    store = StoreManager()
    history = HistoryLogger()
    customer_manager = CustomerManager()

    while True:

        print("\nMini Store System")
        print("1 Manager")
        print("2 Customer Login")
        print("3 Customer Register")
        print("4 Exit")

        role = input("Select: ")

        if role == "1":

            user = input("Username: ")
            pwd = input("Password: ")

            # Simple manager authentication
            if user == "admin" and pwd == "1234":

                manager_menu(store, history)

            else:
                print("Wrong credentials")

        elif role == "2":

            username = input("Username: ")
            password = input("Password: ")

            customer = customer_manager.login(username, password)

            if customer:
                customer_menu(store, history, customer.username)
            else:
                print("Login failed")

        elif role == "3":

            username = input("Choose username: ")
            password = input("Choose password: ")

            print(customer_manager.register(username, password))

        elif role == "4":

            print("Goodbye")
            break


if __name__ == "__main__":
    main()

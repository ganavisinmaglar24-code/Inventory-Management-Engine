
from inventory.inventory import Inventory
from inventory.product import Product, PerishableProduct
from inventory.storage import InventoryStorage
from inventory.exceptions import (
    InventoryError,
    ProductAlreadyExistsError,
    ProductNotFoundError,
    InsufficientStockError,
    InvalidProductError
)


def display_menu():
    print("\n========== INVENTORY MANAGEMENT ENGINE ==========")
    print("1. Add Product")
    print("2. View All Products")
    print("3. Search Product")
    print("4. Remove Product")
    print("5. Update Stock")
    print("6. Calculate Total Inventory Value")
    print("7. Save Inventory")
    print("8. Exit")
    print("=================================================")


def get_integer(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid whole number!")


def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number!")


def main():
    inventory = Inventory()

    try:
        loaded_products = InventoryStorage.load_json("data/inventory.json")

        for product in loaded_products:
            inventory.add_product(product)

        print("Previous inventory loaded successfully!")

    except FileNotFoundError:
        print("No previous inventory found. Starting fresh.")

    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n1. Normal Product")
            print("2. Perishable Product")

            product_type = input("Select product type: ")

            if product_type not in ("1", "2"):
                print("Invalid product type!")
                continue

            record_id = get_integer("Enter product ID: ")
            name = input("Enter product name: ")
            price = get_float("Enter product price: ")
            quantity = get_integer("Enter quantity: ")

            if product_type == "1":
                product = Product(record_id, name, price, quantity)
            else:
                expiry_date = input("Enter expiry date (YYYY-MM-DD): ")
                product = PerishableProduct(
                    record_id, name, price, quantity, expiry_date
                )

            try:
             inventory.add_product(product)
             print("Product added successfully!")

            except ProductAlreadyExistsError:
             print("Error: A product with this ID already exists!")

            except InvalidProductError:
             print("Error: Invalid product information!")

        elif choice == "2":
            products = inventory.get_all_products()

            if not products:
                print("Inventory is empty.")
            else:
                for product in products:
                    print(product.get_details())

        elif choice == "3":
            name = input("Enter product name to search: ")
            results = inventory.search_product(name)

            for product in results:
                print(product.get_details())

            if not results:
                print("No matching products found.")

        
        elif choice == "4":
            record_id = get_integer("Enter product ID to remove: ")

            try:
                inventory.remove_product(record_id)
                print("Product removed successfully!")

            except ProductNotFoundError:
                print("Error: Product not found!")

        elif choice == "5":
            record_id = get_integer("Enter product ID: ")
            quantity = get_integer("Enter stock change (+/-): ")

            try:
                inventory.update_stock(record_id, quantity)
                print("Stock updated successfully!")

            except ProductNotFoundError:
                print("Error: Product not found!")

            except InsufficientStockError:
                print("Error: Insufficient stock available!")

        elif choice == "6":
            print(
                "Total inventory value:",
                inventory.calculate_total_value()
            )

        elif choice == "7":
            InventoryStorage.save_json(
                inventory.get_all_products(),
                "data/inventory.json"
            )
            print("Inventory saved successfully!")

        elif choice == "8":
            InventoryStorage.save_json(
                inventory.get_all_products(),
                "data/inventory.json"
            )
            print("Inventory saved successfully!")
            print("Thank you for using Inventory Management Engine!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

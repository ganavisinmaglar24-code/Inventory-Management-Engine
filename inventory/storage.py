
import json
import csv

from inventory.product import Product, PerishableProduct


class InventoryStorage:
    """Handles saving and loading inventory data."""

    @staticmethod
    def save_json(products, filename):
        data = []

        for product in products:
            details = product.get_details()

            if isinstance(product, PerishableProduct):
                details["product_type"] = "perishable"
            else:
                details["product_type"] = "normal"

            data.append(details)

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    @staticmethod
    def load_json(filename):
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        products = []

        for item in data:
            if item.get("product_type") == "perishable":
                product = PerishableProduct(
                    item["record_id"],
                    item["name"],
                    item["price"],
                    item["quantity"],
                    item["expiry_date"]
                )
            else:
                product = Product(
                    item["record_id"],
                    item["name"],
                    item["price"],
                    item["quantity"]
                )

            products.append(product)

        return products

    @staticmethod
    def save_csv(products, filename):
        fieldnames = [
            "record_id", "name", "price",
            "quantity", "product_type", "expiry_date"
        ]

        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for product in products:
                row = product.get_details()
                row.pop("type", None)

                if isinstance(product, PerishableProduct):
                    row["product_type"] = "perishable"
                    row["expiry_date"] = product.expiry_date
                else:
                    row["product_type"] = "normal"
                    row["expiry_date"] = ""

                writer.writerow(row)

    @staticmethod
    def load_csv(filename):
        products = []

        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if row["product_type"] == "perishable":
                    product = PerishableProduct(
                        int(row["record_id"]),
                        row["name"],
                        float(row["price"]),
                        int(row["quantity"]),
                        row["expiry_date"]
                    )
                else:
                    product = Product(
                        int(row["record_id"]),
                        row["name"],
                        float(row["price"]),
                        int(row["quantity"])
                    )

                products.append(product)

        return products

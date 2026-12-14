from inventory.exceptions import InsufficientStockError
from inventory.product import Product
from inventory.exceptions import (
    ProductAlreadyExistsError,
    ProductNotFoundError
)

class Inventory:
    """Manages products in the inventory."""

    def __init__(self):
        self._products = {}

    def add_product(self, product):
        """Add a new product to inventory."""

        if not isinstance(product, Product):
            raise TypeError("Only Product objects can be added.")

        if product.record_id in self._products:
            raise ProductAlreadyExistsError(
                "Product already exists."
            )

        self._products[product.record_id] = product

    def get_product(self, product_id):
        """Find a product using its ID."""

        if product_id not in self._products:
            raise ProductNotFoundError(
                "Product not found."
            )

        return self._products[product_id]

    def remove_product(self, product_id):
        """Remove a product from inventory."""

        if product_id not in self._products:
            raise ProductNotFoundError(
                "Product not found."
            )

        del self._products[product_id]
        """Remove a product from inventory."""
        
    def update_stock(self, product_id, quantity):
        """Increase or decrease product stock."""

        product = self.get_product(product_id)

        if not isinstance(quantity, int) or isinstance(quantity, bool):
            raise ValueError("Quantity must be a whole number.")

        if product.quantity + quantity < 0:
            raise InsufficientStockError(
                "Not enough stock available."
            )

        product.quantity += quantity

    def search_product(self, name):
        """Search products by name."""

        return [
            product
            for product in self._products.values()
            if name.lower() in product.name.lower()
        ]


        if product_id not in self._products:
            raise ProductNotFoundError(
                "Product not found."
            )

        del self._products[product_id]

    def get_all_products(self):
        """Return all products."""

        return list(self._products.values())

    def calculate_total_value(self):
        """Calculate the total value of all stock."""

        return sum(
            product.calculate_value()
            for product in self._products.values()
        )

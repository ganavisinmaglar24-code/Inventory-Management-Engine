
from inventory.base import BaseRecord


class Product(BaseRecord):
    """Represents a product in the inventory."""

    def __init__(self, product_id, name, price, quantity):
        super().__init__(product_id)

        self.name = name
        self.price = price
        self.quantity = quantity

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError("Price must be a number.")

        if value < 0:
            raise ValueError("Price cannot be negative.")

        self._price = value

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError("Quantity must be a whole number.")

        if value < 0:
            raise ValueError("Quantity cannot be negative.")

        self._quantity = value

    def get_details(self):
        """Return complete product information."""
        return {
            "record_id": self.record_id,
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity
        }

    def calculate_value(self):
        """Calculate the total value of available stock."""
        return self.price * self.quantity
class PerishableProduct(Product):
    """Represents products that have an expiry date."""

    def __init__(self, product_id, name, price, quantity, expiry_date):
        super().__init__(product_id, name, price, quantity)
        self.expiry_date = expiry_date

    def get_details(self):
        """Override the parent method."""
        details = super().get_details()
        details["expiry_date"] = self.expiry_date
        details["type"] = "Perishable"
        return details
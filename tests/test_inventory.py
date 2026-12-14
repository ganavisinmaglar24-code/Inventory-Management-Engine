
import pytest

from inventory.product import Product
from inventory.inventory import Inventory
from inventory.exceptions import (
    ProductAlreadyExistsError,
    ProductNotFoundError,
    InsufficientStockError
)


def test_add_product():
    inventory = Inventory()
    product = Product(1, "Laptop", 50000, 5)

    inventory.add_product(product)

    assert inventory.get_product(1).name == "Laptop"


def test_duplicate_product():
    inventory = Inventory()
    product = Product(1, "Laptop", 50000, 5)

    inventory.add_product(product)

    with pytest.raises(ProductAlreadyExistsError):
        inventory.add_product(product)


def test_product_not_found():
    inventory = Inventory()

    with pytest.raises(ProductNotFoundError):
        inventory.get_product(99)


def test_remove_product():
    inventory = Inventory()
    inventory.add_product(Product(1, "Laptop", 50000, 5))

    inventory.remove_product(1)

    assert inventory.get_all_products() == []


def test_update_stock():
    inventory = Inventory()
    inventory.add_product(Product(1, "Laptop", 50000, 5))

    inventory.update_stock(1, 3)

    assert inventory.get_product(1).quantity == 8


def test_insufficient_stock():
    inventory = Inventory()
    inventory.add_product(Product(1, "Laptop", 50000, 5))

    with pytest.raises(InsufficientStockError):
        inventory.update_stock(1, -10)


def test_search_product():
    inventory = Inventory()
    inventory.add_product(Product(1, "Laptop", 50000, 5))
    inventory.add_product(Product(2, "Mouse", 500, 10))

    results = inventory.search_product("laptop")

    assert len(results) == 1
    assert results[0].name == "Laptop"


def test_total_inventory_value():
    inventory = Inventory()
    inventory.add_product(Product(1, "Laptop", 50000, 5))
    inventory.add_product(Product(2, "Mouse", 500, 10))

    assert inventory.calculate_total_value() == 255000

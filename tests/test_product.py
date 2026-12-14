
import pytest

from inventory.product import Product, PerishableProduct


def test_product_creation():
    product = Product(1, "Laptop", 50000, 5)

    assert product.name == "Laptop"
    assert product.price == 50000
    assert product.quantity == 5


def test_product_stock_value():
    product = Product(1, "Laptop", 50000, 5)

    assert product.calculate_value() == 250000


def test_negative_price():
    with pytest.raises(ValueError):
        Product(1, "Laptop", -50000, 5)


def test_negative_quantity():
    with pytest.raises(ValueError):
        Product(1, "Laptop", 50000, -5)


def test_invalid_quantity():
    with pytest.raises(ValueError):
        Product(1, "Laptop", 50000, 2.5)


def test_perishable_product():
    product = PerishableProduct(
        2, "Milk", 30, 10, "2026-12-20"
    )

    assert product.expiry_date == "2026-12-20"
    assert product.get_details()["type"] == "Perishable"


def test_polymorphism():
    normal = Product(1, "Laptop", 50000, 5)
    perishable = PerishableProduct(
        2, "Milk", 30, 10, "2026-12-20"
    )

    assert "expiry_date" not in normal.get_details()
    assert "expiry_date" in perishable.get_details()

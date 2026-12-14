
from inventory.product import Product, PerishableProduct
from inventory.storage import InventoryStorage


def create_sample_products():
    return [
        Product(1, "Laptop", 50000, 5),
        PerishableProduct(2, "Milk", 30, 10, "2026-12-20")
    ]


def test_save_and_load_json(tmp_path):
    filename = tmp_path / "inventory.json"
    products = create_sample_products()

    InventoryStorage.save_json(products, filename)
    loaded = InventoryStorage.load_json(filename)

    assert len(loaded) == 2
    assert loaded[0].name == "Laptop"
    assert loaded[1].name == "Milk"
    assert isinstance(loaded[1], PerishableProduct)
    assert loaded[1].expiry_date == "2026-12-20"


def test_save_and_load_csv(tmp_path):
    filename = tmp_path / "inventory.csv"
    products = create_sample_products()

    InventoryStorage.save_csv(products, filename)
    loaded = InventoryStorage.load_csv(filename)

    assert len(loaded) == 2
    assert loaded[0].name == "Laptop"
    assert loaded[1].name == "Milk"
    assert isinstance(loaded[1], PerishableProduct)
    assert loaded[1].expiry_date == "2026-12-20"

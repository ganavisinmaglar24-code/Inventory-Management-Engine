
# Inventory Management Engine

## Project Overview

The Inventory Management Engine is a Python-based application designed to manage product records and stock information efficiently. It demonstrates object-oriented programming, custom exception handling, file handling, and automated unit testing.

## Features

- Add and remove products.
- Search products by name.
- Retrieve products using their IDs.
- Update product stock.
- Calculate total inventory value.
- Support normal and perishable products.
- Save and load inventory data using JSON.
- Save and load inventory data using CSV.
- Validate product prices and quantities.
- Handle errors using custom exceptions.
- Automated unit testing with 97% code coverage.

## Technologies Used

- Python 3
- Object-Oriented Programming
- JSON
- CSV
- Pytest
- Pytest-Cov

## Project Structure

```text
Inventory_Management_Engine/
│
├── inventory/
│   ├── __init__.py
│   ├── base.py
│   ├── product.py
│   ├── inventory.py
│   ├── exceptions.py
│   └── storage.py
│
├── tests/
│   ├── test_product.py
│   ├── test_inventory.py
│   └── test_storage.py
│
├── data/
│   ├── inventory.json
│   └── inventory.csv
│
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install the required packages.

```bash
pip install -r requirements.txt
```

## Running Tests

Run all unit tests:

```bash
python -m pytest -v
```

Run tests with code coverage:

```bash
python -m pytest --cov=inventory --cov-report=term-missing
```

## Test Results

- Total test cases: 17
- Passed: 17
- Failed: 0
- Code coverage: 97%

## OOP Concepts Demonstrated

- **Inheritance:** PerishableProduct inherits from Product.
- **Encapsulation:** Properties control access to price and quantity.
- **Polymorphism:** The get_details() method is overridden in PerishableProduct.

## File Handling

The application supports JSON and CSV formats for saving and loading inventory records.

## Conclusion

The Inventory Management Engine demonstrates practical Python programming concepts through a real-world inventory management use case. It combines OOP principles, robust error handling, persistent storage, and automated testing.

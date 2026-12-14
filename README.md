# Inventory Management Engine

A Python-based Inventory Management System that helps manage product records, monitor stock levels, calculate inventory value, and maintain persistent product data.

This project demonstrates practical Python programming concepts, including Object-Oriented Programming (OOP), custom exception handling, file handling, modular programming, and automated testing.

## Features

- Add and remove products.
- Search products by name.
- Retrieve products using unique IDs.
- Update stock quantities.
- Calculate total inventory value.
- Support normal and perishable products.
- Validate product information and numerical inputs.
- Handle errors using custom exceptions.
- Automatically load previously saved inventory when the application starts.
- Automatically save inventory when the application exits.
- Store inventory data using JSON and CSV formats.
- Interactive command-line interface (CLI).
- Automated unit testing using Pytest.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| OOP | Code organization and reusability |
| JSON | Inventory data persistence |
| CSV | Tabular data storage |
| Pytest | Automated testing |
| Pytest-Cov | Code coverage analysis |
| Git and GitHub | Version control and project hosting |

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
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ganavisinmaglar24-code/Inventory-Management-Engine.git
```

### 2. Navigate to the project directory

```bash
cd Inventory-Management-Engine
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start the interactive inventory management application:

```bash
python main.py
```

The application displays the following menu:

```text
========== INVENTORY MANAGEMENT ENGINE ==========

1. Add Product
2. View All Products
3. Search Product
4. Remove Product
5. Update Stock
6. Calculate Total Inventory Value
7. Save Inventory
8. Exit

=================================================
```

Select an option and follow the instructions displayed in the terminal.

The application automatically loads previously saved inventory records and saves the current inventory when exiting.

## Sample Operations

| Operation | Description |
|---|---|
| Add Product | Add normal or perishable products |
| View Products | Display all available products |
| Search Product | Find products by name |
| Remove Product | Delete a product using its ID |
| Update Stock | Increase or decrease stock |
| Calculate Value | Calculate the total inventory value |
| Save Inventory | Save records to JSON |

## Exception Handling

The application uses custom exceptions to handle inventory-related errors.

- `InventoryError` – Base exception.
- `ProductAlreadyExistsError` – Raised when a duplicate product is added.
- `ProductNotFoundError` – Raised when a requested product does not exist.
- `InvalidProductError` – Raised when product information is invalid.
- `InsufficientStockError` – Raised when requested stock is unavailable.

Input validation also prevents invalid numerical entries from crashing the CLI.

## Running Automated Tests

Run all unit tests:

```bash
python -m pytest -v
```

Run tests with code coverage:

```bash
python -m pytest --cov=inventory --cov-report=term-missing
```

## Test Results

The project currently contains 17 automated test cases.

| Metric | Result |
|---|---:|
| Total test cases | 17 |
| Passed | 17 |
| Failed | 0 |
| Overall code coverage | 97% |

The coverage report measures the `inventory` package.

## OOP Concepts Demonstrated

**1. Inheritance**

`PerishableProduct` inherits common properties and methods from the `Product` class.

**2. Encapsulation**

Product attributes are managed through controlled properties and validation.

**3. Polymorphism**

The `get_details()` method is overridden in `PerishableProduct` to provide product-specific information.

**4. Abstraction**

The base product class provides a common structure for different product types.

## File Handling

The project supports persistent inventory storage through:

- **JSON:** Stores inventory records in a structured format.
- **CSV:** Stores inventory records in a tabular format.

The storage module supports saving and loading inventory records in both formats.

## Future Enhancements

- Graphical user interface (GUI).
- Database integration using SQLite or MySQL.
- Product category management.
- Low-stock notifications.
- Inventory reports and analytics.

## Conclusion

The Inventory Management Engine demonstrates the practical application of Python programming concepts through a real-world inventory management use case.

It combines modular programming, OOP principles, custom exception handling, persistent data storage, an interactive CLI, and automated testing to create a structured and maintainable application.

## Author

**Ganavi S M**

GitHub: https://github.com/ganavisinmaglar24-code
## Project Screenshots

### Main Menu
![Main Menu](screenshots/main-menu.png)

### Product Management
![Product Management](screenshots/product-management.png)

### Error Handling
![Error Handling](screenshots/error-handling.png)

### Automated Testing
![Test Results](screenshots/test-results.png)
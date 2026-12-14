
class InventoryError(Exception):
    """Base exception for inventory-related errors."""
    pass


class ProductAlreadyExistsError(InventoryError):
    """Raised when a duplicate product is added."""
    pass


class ProductNotFoundError(InventoryError):
    """Raised when a product does not exist."""
    pass


class InvalidProductError(InventoryError):
    """Raised when product information is invalid."""
    pass


class InsufficientStockError(InventoryError):
    """Raised when requested stock is unavailable."""
    pass

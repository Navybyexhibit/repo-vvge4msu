"""Inventory management model."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional

from src.utils.validators import ensure_in_range, ensure_non_negative


@dataclass
class Product:
    """Represents a product in inventory."""

    sku: str
    name: str
    price: float
    quantity: int = 0
    category: str = ""
    description: str = ""

    def is_in_stock(self) -> bool:
        """Check if product is in stock."""
        return self.quantity > 0

    def add_stock(self, amount: int) -> None:
        """Add stock quantity."""
        ensure_non_negative(amount, "Cannot add negative stock")
        self.quantity += amount

    def remove_stock(self, amount: int) -> bool:
        """Remove stock. Returns False if insufficient stock."""
        ensure_non_negative(amount, "Cannot remove negative stock")
        if amount > self.quantity:
            return False
        self.quantity -= amount
        return True

    @property
    def total_value(self) -> float:
        """Calculate total value of stock."""
        return self.price * self.quantity

    def apply_discount(self, percentage: float) -> float:
        """Apply discount and return new price."""
        ensure_in_range(percentage, 0, 100, "Discount must be between 0 and 100")
        self.price = self.price * (1 - percentage / 100)
        return self.price


@dataclass
class Inventory:
    """Manages a collection of products."""

    products: Dict[str, Product] = field(default_factory=dict)

    def add_product(self, product: Product) -> bool:
        """Add a product. Returns False if SKU already exists."""
        if product.sku in self.products:
            return False
        self.products[product.sku] = product
        return True

    def remove_product(self, sku: str) -> bool:
        """Remove a product by SKU."""
        if sku in self.products:
            del self.products[sku]
            return True
        return False

    def get_product(self, sku: str) -> Optional[Product]:
        """Get a product by SKU."""
        return self.products.get(sku)

    def search_by_name(self, query: str) -> List[Product]:
        """Search products by name (case-insensitive)."""
        query_lower = query.lower()
        return [p for p in self.products.values() if query_lower in p.name.lower()]

    def get_by_category(self, category: str) -> List[Product]:
        """Get all products in a category."""
        return [p for p in self.products.values() if p.category == category]

    def get_low_stock(self, threshold: int = 5) -> List[Product]:
        """Get products with stock below threshold."""
        return [p for p in self.products.values() if p.quantity < threshold]

    def get_out_of_stock(self) -> List[Product]:
        """Get products with zero stock."""
        return [p for p in self.products.values() if not p.is_in_stock()]

    @property
    def total_products(self) -> int:
        """Total number of unique products."""
        return len(self.products)

    @property
    def total_value(self) -> float:
        """Total value of all inventory."""
        return sum(p.total_value for p in self.products.values())

    def to_report(self) -> dict:
        """Generate inventory report."""
        return {
            "total_products": self.total_products,
            "total_value": self.total_value,
            "out_of_stock_count": len(self.get_out_of_stock()),
            "low_stock_count": len(self.get_low_stock()),
            "categories": list(set(p.category for p in self.products.values() if p.category)),
        }

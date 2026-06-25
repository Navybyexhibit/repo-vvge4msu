"""Unit tests for inventory model."""

import pytest

from src.models.inventory import Inventory, Product


class TestProduct:
    def setup_method(self):
        self.product = Product(
            sku="PROD-001", name="Widget", price=9.99, quantity=10, category="hardware"
        )

    def test_creation(self):
        assert self.product.sku == "PROD-001"
        assert self.product.name == "Widget"
        assert self.product.price == 9.99
        assert self.product.quantity == 10

    def test_is_in_stock(self):
        assert self.product.is_in_stock() is True

    def test_is_in_stock_empty(self):
        p = Product(sku="X", name="X", price=1.0, quantity=0)
        assert p.is_in_stock() is False

    def test_add_stock(self):
        self.product.add_stock(5)
        assert self.product.quantity == 15

    def test_add_stock_negative_raises(self):
        with pytest.raises(ValueError):
            self.product.add_stock(-1)

    def test_remove_stock(self):
        result = self.product.remove_stock(3)
        assert result is True
        assert self.product.quantity == 7

    def test_remove_stock_insufficient(self):
        result = self.product.remove_stock(20)
        assert result is False
        assert self.product.quantity == 10

    def test_remove_stock_negative_raises(self):
        with pytest.raises(ValueError):
            self.product.remove_stock(-1)

    def test_total_value(self):
        assert self.product.total_value == pytest.approx(99.9)

    def test_apply_discount(self):
        new_price = self.product.apply_discount(10)
        assert new_price == pytest.approx(8.991)
        assert self.product.price == pytest.approx(8.991)

    def test_apply_discount_zero(self):
        new_price = self.product.apply_discount(0)
        assert new_price == pytest.approx(9.99)

    def test_apply_discount_100(self):
        new_price = self.product.apply_discount(100)
        assert new_price == pytest.approx(0.0)

    def test_apply_discount_invalid_negative(self):
        with pytest.raises(ValueError):
            self.product.apply_discount(-10)

    def test_apply_discount_invalid_over_100(self):
        with pytest.raises(ValueError):
            self.product.apply_discount(101)


class TestInventory:
    def setup_method(self):
        self.inventory = Inventory()
        self.p1 = Product(sku="A1", name="Alpha Widget", price=10.0, quantity=5, category="widgets")
        self.p2 = Product(sku="B2", name="Beta Gadget", price=20.0, quantity=0, category="gadgets")
        self.p3 = Product(sku="C3", name="Gamma Widget", price=15.0, quantity=3, category="widgets")

    def test_add_product(self):
        result = self.inventory.add_product(self.p1)
        assert result is True
        assert self.inventory.total_products == 1

    def test_add_duplicate_product(self):
        self.inventory.add_product(self.p1)
        result = self.inventory.add_product(self.p1)
        assert result is False

    def test_remove_product(self):
        self.inventory.add_product(self.p1)
        result = self.inventory.remove_product("A1")
        assert result is True
        assert self.inventory.total_products == 0

    def test_remove_nonexistent(self):
        result = self.inventory.remove_product("NONE")
        assert result is False

    def test_get_product(self):
        self.inventory.add_product(self.p1)
        p = self.inventory.get_product("A1")
        assert p is not None
        assert p.name == "Alpha Widget"

    def test_get_product_not_found(self):
        assert self.inventory.get_product("NONE") is None

    def test_search_by_name(self):
        self.inventory.add_product(self.p1)
        self.inventory.add_product(self.p2)
        self.inventory.add_product(self.p3)
        results = self.inventory.search_by_name("widget")
        assert len(results) == 2

    def test_search_by_name_no_results(self):
        self.inventory.add_product(self.p1)
        results = self.inventory.search_by_name("nonexistent")
        assert len(results) == 0

    def test_get_by_category(self):
        self.inventory.add_product(self.p1)
        self.inventory.add_product(self.p2)
        self.inventory.add_product(self.p3)
        results = self.inventory.get_by_category("widgets")
        assert len(results) == 2

    def test_get_low_stock(self):
        self.inventory.add_product(self.p1)
        self.inventory.add_product(self.p2)
        self.inventory.add_product(self.p3)
        results = self.inventory.get_low_stock(threshold=5)
        assert len(results) == 2  # p2 (0) and p3 (3)

    def test_get_out_of_stock(self):
        self.inventory.add_product(self.p1)
        self.inventory.add_product(self.p2)
        results = self.inventory.get_out_of_stock()
        assert len(results) == 1
        assert results[0].sku == "B2"

    def test_total_value(self):
        self.inventory.add_product(self.p1)
        self.inventory.add_product(self.p2)
        # p1: 10 * 5 = 50, p2: 20 * 0 = 0
        assert self.inventory.total_value == pytest.approx(50.0)

    def test_to_report(self):
        self.inventory.add_product(self.p1)
        self.inventory.add_product(self.p2)
        self.inventory.add_product(self.p3)
        report = self.inventory.to_report()
        assert report["total_products"] == 3
        assert report["out_of_stock_count"] == 1
        assert "widgets" in report["categories"]
        assert "gadgets" in report["categories"]

import pytest
from models import MenuItem, Menu, Order, Customer


# --- MenuItem Tests ---

class TestMenuItem:
    def test_create_item_with_all_attributes(self):
        item = MenuItem("Spicy Burger", 8.99, "Entrees", 4)
        assert item.name == "Spicy Burger"
        assert item.price == 8.99
        assert item.category == "Entrees"
        assert item.popularity == 4

    def test_str_includes_name_and_price(self):
        item = MenuItem("Large Soda", 2.49, "Drinks", 3)
        text = str(item)
        assert "Large Soda" in text
        assert "$2.49" in text


# --- Menu Tests ---

class TestMenu:
    @pytest.fixture
    def sample_menu(self):
        menu = Menu()
        menu.add_item(MenuItem("Spicy Burger", 8.99, "Entrees", 4))
        menu.add_item(MenuItem("Grilled Chicken", 10.49, "Entrees", 5))
        menu.add_item(MenuItem("Large Soda", 2.49, "Drinks", 3))
        menu.add_item(MenuItem("Iced Tea", 1.99, "Drinks", 4))
        menu.add_item(MenuItem("Chocolate Cake", 5.99, "Desserts", 5))
        menu.add_item(MenuItem("Fruit Cup", 3.49, "Desserts", 2))
        return menu

    def test_add_item_increases_count(self):
        menu = Menu()
        assert len(menu.items) == 0
        menu.add_item(MenuItem("Fries", 3.99, "Sides", 3))
        assert len(menu.items) == 1

    def test_filter_by_category_returns_only_matching(self, sample_menu):
        drinks = sample_menu.filter_by_category("Drinks")
        assert len(drinks) == 2
        assert all(item.category == "Drinks" for item in drinks)

    def test_filter_by_category_nonexistent_returns_empty(self, sample_menu):
        result = sample_menu.filter_by_category("Sushi")
        assert result == []

    def test_sort_by_price_ascending(self, sample_menu):
        sorted_items = sample_menu.sort_by_price(ascending=True)
        prices = [item.price for item in sorted_items]
        assert prices == sorted(prices)

    def test_sort_by_price_descending(self, sample_menu):
        sorted_items = sample_menu.sort_by_price(ascending=False)
        prices = [item.price for item in sorted_items]
        assert prices == sorted(prices, reverse=True)

    def test_sort_by_popularity_descending_default(self, sample_menu):
        sorted_items = sample_menu.sort_by_popularity()
        popularities = [item.popularity for item in sorted_items]
        assert popularities == sorted(popularities, reverse=True)

    def test_sort_does_not_mutate_original(self, sample_menu):
        original_order = [item.name for item in sample_menu.items]
        sample_menu.sort_by_price()
        current_order = [item.name for item in sample_menu.items]
        assert original_order == current_order


# --- Order Tests ---

class TestOrder:
    def test_calculate_total_with_multiple_items(self):
        order = Order()
        order.add_item(MenuItem("Burger", 10.00, "Entrees", 4))
        order.add_item(MenuItem("Soda", 5.00, "Drinks", 3))
        assert order.get_total() == 15.00

    def test_order_total_is_zero_when_empty(self):
        order = Order()
        assert order.get_total() == 0

    def test_order_str_shows_empty_when_no_items(self):
        order = Order()
        assert "empty" in str(order).lower()

    def test_order_str_shows_item_names(self):
        order = Order()
        order.add_item(MenuItem("Burger", 10.00, "Entrees", 4))
        order.add_item(MenuItem("Soda", 5.00, "Drinks", 3))
        text = str(order)
        assert "Burger" in text
        assert "Soda" in text

    def test_add_item_increases_item_count(self):
        order = Order()
        assert len(order.items) == 0
        order.add_item(MenuItem("Fries", 3.99, "Sides", 3))
        assert len(order.items) == 1


# --- Customer Tests ---

class TestCustomer:
    def test_new_customer_is_unverified(self):
        customer = Customer("Alice")
        assert customer.is_verified() is False

    def test_customer_becomes_verified_after_order(self):
        customer = Customer("Alice")
        order = Order()
        order.add_item(MenuItem("Burger", 10.00, "Entrees", 4))
        customer.add_order(order)
        assert customer.is_verified() is True

    def test_customer_tracks_multiple_orders(self):
        customer = Customer("Bob")
        customer.add_order(Order())
        customer.add_order(Order())
        assert len(customer.order_history) == 2

    def test_customer_str_shows_name_and_status(self):
        customer = Customer("Charlie")
        text = str(customer)
        assert "Charlie" in text
        assert "unverified" in text

"""Shopping cart operations."""

from datetime import datetime
from core.models import CartItem, SaleRecord


class CartManager:
    """Handles a customer's cart."""

    def __init__(self, store, customer_username):

        self.store = store
        self.customer_username = customer_username
        self.items = []

    def add_item(self, product_name, quantity):
        """Add item to cart."""

        product = self.store.find_product(product_name)

        if not product:
            return "Product not found"

        if product.stock < quantity:
            return "Not enough stock"

        for item in self.items:

            if item.product.name.lower() == product_name.lower():

                item.quantity += quantity
                product.stock -= quantity
                self.store._save_all()

                return "Cart updated"

        new_item = CartItem(product, quantity)

        self.items.append(new_item)

        product.stock -= quantity

        self.store._save_all()

        return "Item added to cart"

    def remove_item(self, product_name):
        """Remove item from cart."""

        for item in self.items:

            if item.product.name.lower() == product_name.lower():

                item.product.stock += item.quantity

                self.items.remove(item)

                self.store._save_all()

                return "Item removed"

        return "Item not found"

    def get_total(self):
        """Calculate cart total."""

        return sum(
            item.product.price * item.quantity
            for item in self.items
        )

    def checkout(self):
        """Create sale record and clear cart."""

        if not self.items:
            return None

        items_summary = []

        for item in self.items:

            items_summary.append({
                "name": item.product.name,
                "quantity": item.quantity,
                "price": item.product.price
            })

        record = SaleRecord(
            customer_username=self.customer_username,
            date=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            items=items_summary,
            total_amount=self.get_total()
        )

        self.items = []

        return record

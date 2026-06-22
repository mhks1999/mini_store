"""Store inventory management."""

from core.models import Product
from data.repository import JsonRepository


class StoreManager:
    """Manages store products."""

    def __init__(self):

        self.repo = JsonRepository("products.json")

        # Convert dictionaries to Product objects
        self.products = [Product(**p) for p in self.repo.load()]

    def add_product(self, name, price, stock, category):
        """Add product or increase stock."""

        for product in self.products:

            if product.name.lower() == name.lower():

                product.stock += stock
                self._save_all()
                return

        new_product = Product(name, price, stock, category)

        self.products.append(new_product)

        self._save_all()

    def find_product(self, name):
        """Find product by name."""

        for product in self.products:

            if product.name.lower() == name.lower():
                return product

        return None

    def _save_all(self):
        """Persist products to storage."""

        data = [p.__dict__ for p in self.products]

        self.repo.save(data)

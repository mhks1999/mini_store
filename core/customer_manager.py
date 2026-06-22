"""Customer account management."""

from core.models import Customer
from data.repository import JsonRepository


class CustomerManager:
    """Handles customer registration and login."""

    def __init__(self):

        self.repo = JsonRepository("customers.json")

        self.customers = [Customer(**c) for c in self.repo.load()]

    def register(self, username, password):
        """Register a new customer."""

        for c in self.customers:

            if c.username == username:
                return "Username already exists"

        new_customer = Customer(username, password)

        self.customers.append(new_customer)

        self.repo.save([c.__dict__ for c in self.customers])

        return "Registration successful"

    def login(self, username, password):
        """Authenticate a customer."""

        for c in self.customers:

            if c.username == username and c.password == password:
                return c

        return None

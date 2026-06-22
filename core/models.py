"""Data models used in the store system."""

from dataclasses import dataclass
from typing import List


@dataclass
class Product:
    """Represents a store product."""
    name: str
    price: float
    stock: int
    category: str


@dataclass
class CartItem:
    """Item stored in a shopping cart."""
    product: Product
    quantity: int


@dataclass
class Customer:
    """Registered customer account."""
    username: str
    password: str


@dataclass
class SaleRecord:
    """Completed purchase record."""
    customer_username: str
    date: str
    items: List[dict]
    total_amount: float

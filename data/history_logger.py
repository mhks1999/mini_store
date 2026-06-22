"""Sales history management."""

from data.repository import JsonRepository
from core.models import SaleRecord


class HistoryLogger:
    """Stores and retrieves sales records."""

    def __init__(self):
        self.repo = JsonRepository("sales_history.json")

    def log_sale(self, record: SaleRecord):
        """Save a completed sale."""

        history = self.repo.load()

        history.append(record.__dict__)

        self.repo.save(history)

    def get_customer_history(self, username):
        """Return orders of a specific customer."""

        history = self.repo.load()

        return [
            sale for sale in history
            if sale["customer_username"] == username
        ]

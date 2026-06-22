"""Simple JSON storage handler."""

import json
import os


class JsonRepository:
    """Handles saving and loading JSON files."""

    def __init__(self, filename: str):

        os.makedirs("data", exist_ok=True)

        # Path to the JSON file
        self.path = os.path.join("data", filename)

    def save(self, data: list):
        """Write data to file."""

        with open(self.path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load(self):
        """Read data from file."""

        if not os.path.exists(self.path):
            return []

        with open(self.path, "r", encoding="utf-8") as file:
            return json.load(file)

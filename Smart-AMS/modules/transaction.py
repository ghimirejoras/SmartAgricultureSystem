# modules/transaction.py

from datetime import date

class Transaction:
    def __init__(self, txn_id, farmer, amount, service_type):
        if farmer is None:
            raise ValueError("Transaction must have a valid Farmer.")
        self.txn_id = txn_id
        self.farmer = farmer
        self.amount = amount
        self.service_type = service_type
        self.date = str(date.today())

    def generate_receipt(self):
        return f"""
--- Receipt ---
Transaction ID: {self.txn_id}
Farmer: {self.farmer.name}
Service: {self.service_type}
Date: {self.date}
Amount Paid: ${self.amount:.2f}
-------------------
"""

    def to_dict(self):
        return {
            "txn_id": self.txn_id,
            "farmer_id": self.farmer.farmer_id,
            "amount": self.amount,
            "service_type": self.service_type,
            "date": self.date,
        }

    @classmethod
    def from_dict(cls, data, farmer):
        # Use the already-resolved farmer object
        return cls(
            data["txn_id"],
            farmer,  # this is now a Farmer object, no lookup needed
            data["amount"],
            data["service_type"]
        )

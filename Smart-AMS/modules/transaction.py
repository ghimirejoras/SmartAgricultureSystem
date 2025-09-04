# transaction.py


from datetime import date

class Transaction:
    def __init__(self, txn_id, farmer, amount, service_type):
        self.txn_id = txn_id
        self.farmer = farmer
        self.amount = amount
        self.service_type = service_type
        self.date = str(date.today())

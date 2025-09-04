# management_system.py




class AgricultureManagementSystem:
    def __init__(self):
        self.farmers = []
        self.transactions = []
        self.tasks = []

    def register_farmer(self, farmer):
        self.farmers.append(farmer)

    def schedule_task(self, task):
        self.tasks.append(task)

    def process_payment(self, txn):
        self.transactions.append(txn)

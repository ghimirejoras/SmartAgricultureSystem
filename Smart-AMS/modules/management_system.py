# modules/management_system.py

import json
from pathlib import Path
from modules.farmer import Farmer
from modules.technician import Technician
from modules.farm_task import FarmTask
from modules.transaction import Transaction

DATA_FILE = Path("persistent_data/storage.json")

class AgricultureManagementSystem:
    def __init__(self):
        self.farmers = []
        self.technicians = []
        self.tasks = []
        self.transactions = []
        self.load_data()

    # ---------------- Save Data ----------------
    def save_data(self):
        data = {
            "farmers": [f.to_dict() for f in self.farmers],
            "technicians": [t.to_dict() for t in self.technicians],
            "tasks": [task.to_dict() for task in self.tasks],
            "transactions": [txn.to_dict() for txn in self.transactions],
        }
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)

    # ---------------- Load Data ----------------
    def load_data(self):
        if DATA_FILE.exists():
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                # Load farmers first
                self.farmers = [Farmer.from_dict(fd) for fd in data.get("farmers", [])]
                # Load technicians
                self.technicians = [Technician.from_dict(td) for td in data.get("technicians", [])]
                # Load tasks
                self.tasks = [FarmTask.from_dict(td) for td in data.get("tasks", [])]
                # Load transactions and link to existing farmers
                self.transactions = []
                for tx in data.get("transactions", []):
                    farmer_id = tx.get("farmer_id")
                    farmer = next((f for f in self.farmers if f.farmer_id == farmer_id), None)
                    if farmer:  # only add transaction if farmer exists
                        self.transactions.append(Transaction.from_dict(tx, farmer))

    # ---------------- Farmer Methods ----------------
    def register_farmer(self, farmer):
        self.farmers.append(farmer)

    def view_farmers(self):
        return [(f.farmer_id, f.name, f.farm_type) for f in self.farmers]

    def remove_farmer(self, farmer_id: str):
        self.farmers = [f for f in self.farmers if f.farmer_id != farmer_id.strip()]

    def view_farmer_log(self, farmer_id: str):
        farmer = next((f for f in self.farmers if f.farmer_id == farmer_id.strip()), None)
        return farmer.observations if farmer else []

    # ---------------- Technician Methods ----------------
    def add_technician(self, technician):
        self.technicians.append(technician)

    # ---------------- Task Methods ----------------
    def schedule_task(self, task_obj):
        self.tasks.append(task_obj)

    # ---------------- Transaction Methods ----------------
    def process_payment(self, txn):
        self.transactions.append(txn)

    # ---------------- Financial Report ----------------
    def generate_financial_report(self):
        if not self.transactions:
            return {
                "Total Revenue": 0,
                "Top Service": "N/A",
                "Active Farmers": len(self.farmers),
            }

        total_revenue = sum(txn.amount for txn in self.transactions)
        top_service = max(
            set(txn.service_type for txn in self.transactions),
            key=lambda s: sum(1 for t in self.transactions if t.service_type == s),
        )

        return {
            "Total Revenue": total_revenue,
            "Top Service": top_service,
            "Active Farmers": len(self.farmers),
        }

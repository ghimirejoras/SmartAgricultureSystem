import unittest
from modules.farmer import Farmer
from modules.technician import Technician
from modules.farm_task import FarmTask
from modules.transaction import Transaction
from modules.management_system import AgricultureManagementSystem

class TestSAMS(unittest.TestCase):

    def setUp(self):
        self.system = AgricultureManagementSystem()
        # Clean initial data for test isolation
        self.system.farmers = []
        self.system.technicians = []
        self.system.tasks = []
        self.system.transactions = []

        self.farmer = Farmer("F001", "John Doe", "Crop")
        self.technician = Technician("T001", "Alice Smith", "Irrigation")
        self.task = FarmTask("Task001", "Irrigation in Plot A", target_date="2025-09-01")
        self.txn = Transaction("TX001", self.farmer, 100.0, "Fertilizer")

    def test_register_farmer(self):
        self.system.register_farmer(self.farmer)
        self.assertIn(self.farmer, self.system.farmers)

    def test_add_technician(self):
        self.system.add_technician(self.technician)
        self.assertIn(self.technician, self.system.technicians)

    def test_schedule_task(self):
        self.system.schedule_task(self.task)
        self.assertIn(self.task, self.system.tasks)

    def test_process_payment(self):
        self.system.process_payment(self.txn)
        self.assertIn(self.txn, self.system.transactions)

    def test_generate_financial_report(self):
        self.system.process_payment(self.txn)
        report = self.system.generate_financial_report()
        self.assertEqual(report["Total Revenue"], 100.0)
        self.assertEqual(report["Top Service"], "Fertilizer")
        self.assertEqual(report["Active Farmers"], 0)

    def test_log_and_view_farmer_observation(self):
        # Log observation
        self.system.register_farmer(self.farmer)
        self.farmer.log_observation("Soil Moisture: 30%")
        logs = self.system.view_farmer_log("F001")
        self.assertIn("Soil Moisture: 30%", logs)

    def test_remove_farmer(self):
        self.system.register_farmer(self.farmer)
        self.system.remove_farmer("F001")
        self.assertNotIn(self.farmer, self.system.farmers)

    def test_multiple_tasks_and_payments(self):
        # Register farmer
        self.system.register_farmer(self.farmer)
        # Schedule multiple tasks
        task2 = FarmTask("Task002", "Fertilization in Plot B", target_date="2025-09-10")
        self.system.schedule_task(task2)
        self.assertIn(task2, self.system.tasks)

        # Process multiple payments
        txn2 = Transaction("TX002", self.farmer, 50.0, "Tools")
        self.system.process_payment(txn2)
        self.assertIn(txn2, self.system.transactions)

        # Check financial report sums
        self.system.process_payment(self.txn)
        report = self.system.generate_financial_report()
        self.assertEqual(report["Total Revenue"], 150.0)
        self.assertIn(report["Top Service"], ["Fertilizer", "Tools"])

if __name__ == "__main__":
    unittest.main()

from modules.farmer import Farmer
from modules.technician import Technician
from modules.farm_task import FarmTask
from modules.transaction import Transaction
from modules.management_system import AgricultureManagementSystem

system = AgricultureManagementSystem()

def menu():
    while True:
        print("\n=== Smart Agriculture Monitoring System (SAMS) ===")
        print("1. Register New Farmer")
        print("2. View All Farmers")
        print("3. Schedule Farming Task")
        print("4. Process Payment")
        print("5. Generate Financial Report")
        print("6. Log Farmer Observation")
        print("7. View Farmer Log")
        print("8. Exit")

        choice = input("Enter your choice: ").strip()

        # ---------------- Register Farmer ----------------
        if choice == "1":
            fid = input("Farmer ID: ").strip()
            name = input("Name: ").strip()
            ftype = input("Farm Type: ").strip()
            if fid and name:
                if any(f.farmer_id == fid for f in system.farmers):
                    print("Farmer ID already exists. Use a unique ID.")
                else:
                    farmer = Farmer(fid, name, ftype)
                    system.register_farmer(farmer)
                    system.save_data()
                    print("Farmer registered successfully.")
            else:
                print("Invalid input. Try again.")

        # ---------------- View All Farmers ----------------
        elif choice == "2":
            farmers = system.view_farmers()
            if not farmers:
                print("No farmers registered yet.")
            else:
                for f in farmers:
                    print(f)

        # ---------------- Schedule Task ----------------
        elif choice == "3":
            tid = input("Task ID: ").strip()
            desc = input("Task Description: ").strip()
            target_date = input("Target Date (YYYY-MM-DD): ").strip()
            if tid and desc and target_date:
                task = FarmTask(tid, desc, target_date=target_date)
                system.schedule_task(task)
                system.save_data()
                print("Task scheduled successfully.")
            else:
                print("Invalid input.")

        # ---------------- Process Payment ----------------
        elif choice == "4":
            txn_id = input("Transaction ID: ").strip()
            farmer_id = input("Farmer ID: ").strip()
            farmer = next((f for f in system.farmers if f.farmer_id == farmer_id), None)
            if farmer:
                try:
                    amount = float(input("Amount Paid: ").strip())
                    service = input("Service Type: ").strip()
                    txn = Transaction(txn_id, farmer, amount, service)
                    system.process_payment(txn)
                    system.save_data()
                    print(txn.generate_receipt())
                except ValueError:
                    print("Invalid amount entered.")
            else:
                print("Farmer not found.")

        # ---------------- Generate Financial Report ----------------
        elif choice == "5":
            report = system.generate_financial_report()
            print("\nFinancial Report")
            for k, v in report.items():
                print(f"{k}: {v}")

        # ---------------- Log Farmer Observation ----------------
        elif choice == "6":
            fid = input("Farmer ID: ").strip()
            farmer = next((f for f in system.farmers if f.farmer_id == fid), None)
            if farmer:
                observation = input("Enter observation (soil, weather, etc.): ").strip()
                if observation:
                    farmer.log_observation(observation)
                    system.save_data()
                    print("Observation logged successfully.")
                else:
                    print("No observation entered.")
            else:
                print("Farmer not found.")

        # ---------------- View Farmer Log ----------------
        elif choice == "7":
            fid = input("Farmer ID: ").strip()
            logs = system.view_farmer_log(fid)
            print("Observations:", logs if logs else "No logs available.")

        # ---------------- Exit ----------------
        elif choice == "8":
            print("Exiting SAMS. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    menu()

class FarmTask:
    def __init__(self, task_id, description, target_date, technician=None, status="Pending"):
        self.task_id = task_id
        self.description = description
        self.target_date = target_date
        self.technician = technician
        self.status = status

    def assign_to_farmer(self, farmer):
        farmer.assign_task(self)

    def mark_complete(self):
        self.status = "Completed"

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "description": self.description,
            "technician": self.technician,
            "target_date": self.target_date,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["task_id"],
            data["description"],
            data["target_date"],
            data.get("technician"),
            data.get("status", "Pending")
        )

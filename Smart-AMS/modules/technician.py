class Technician:
    def __init__(self, tech_id, name, specialization):
        self.tech_id = tech_id
        self.name = name
        self.specialization = specialization
        self.assigned_tasks = []

    def assign_task(self, task):
        if task not in self.assigned_tasks:
            self.assigned_tasks.append(task)

    def to_dict(self):
        return {
            "tech_id": self.tech_id,
            "name": self.name,
            "specialization": self.specialization,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["tech_id"], data["name"], data["specialization"])

class Farmer:
    def __init__(self, farmer_id, name, farm_type):
        self.farmer_id = farmer_id
        self.name = name
        self.farm_type = farm_type
        self.current_tasks = []
        self.observations = []

    def assign_task(self, task):
        if task not in self.current_tasks:
            self.current_tasks.append(task)

    def log_observation(self, observation):
        if observation:
            self.observations.append(observation)

    def to_dict(self):
        return {
            "farmer_id": self.farmer_id,
            "name": self.name,
            "farm_type": self.farm_type,
            "observations": self.observations,
        }

    @classmethod
    def from_dict(cls, data):
        f = cls(data["farmer_id"], data["name"], data["farm_type"])
        f.observations = data.get("observations", [])
        return f

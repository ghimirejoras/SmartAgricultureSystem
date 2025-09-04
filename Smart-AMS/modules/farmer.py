# farmer.py



class Farmer:
    def __init__(self, farmer_id, name, farm_type, image_path=None):
        self.farmer_id = farmer_id
        self.name = name
        self.farm_type = farm_type
        self.image_path = image_path
        self.current_tasks = []
        self.observations = []
        self.transactions = []

    def assign_task(self, task):
        if task not in self.current_tasks:
            self.current_tasks.append(task)

    def log_observation(self, observation):
        if observation:
            self.observations.append(observation)

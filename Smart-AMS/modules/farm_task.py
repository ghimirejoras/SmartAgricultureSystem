# farmtask.py





class FarmTask:
    def __init__(self, task_id, description, target_date, technician=None):
        self.task_id = task_id
        self.description = description
        self.target_date = target_date
        self.technician = technician

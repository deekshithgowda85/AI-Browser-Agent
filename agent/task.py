class Task:
    def __init__(self, goal):
        self.goal = goal
        self.actions = []
        self.is_complete = False
        self.status = "in_progress"
    
    def add_action(self, action, result):
        self.actions.append({
            "action": action,
            "result": result,
            "timestamp": self._get_timestamp()
        })
    
    def add_step(self, action, result):
        """Add a step to the task history (alias for add_action)"""
        self.add_action(action, result)
    
    @property
    def history(self):
        """Return the task history for the planner"""
        return self.actions
    
    def complete(self):
        self.is_complete = True
        self.status = "completed"
    
    def _get_timestamp(self):
        import datetime
        return datetime.datetime.now().isoformat()

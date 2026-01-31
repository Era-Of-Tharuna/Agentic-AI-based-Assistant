class Memory:
    def __init__(self):
        self.last_intent = None
        self.last_plan = None
        self.awaiting_confirmation = False

    def update(self, intent=None, plan=None):
        if intent:
            self.last_intent = intent
        if plan:
            self.last_plan = plan

    def set_confirmation(self, value: bool):
        self.awaiting_confirmation = value

    def has_pending_action(self):
        return self.awaiting_confirmation and self.last_intent is not None

    def clear(self):
        self.awaiting_confirmation = False

class PlannerAgent:
    def plan(self, intent):
        plans = {
            "OPEN_CHROME": ["open_browser"],
            "OPEN_CALCULATOR": ["open_calculator"],
            "GET_TIME": ["tell_time"],
            "EXIT": ["exit"]
        }
        return plans.get(intent, [])

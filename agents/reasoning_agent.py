import json

class ReasoningAgent:
    def __init__(self, path="data/intents.json"):
        with open(path, "r") as f:
            self.intents = json.load(f)

    def infer(self, text):
        text = text.lower()
        for intent, keywords in self.intents.items():
            for k in keywords:
                if k in text:
                    return intent, 0.85
        return "UNKNOWN", 0.2

    def detect_followup(self, text):
        text = text.lower().strip()

        if text in ["yes", "yeah", "yep", "sure", "okay", "ok"]:
            return "CONFIRM"

        if text in ["no", "nope", "cancel", "stop"]:
            return "CANCEL"

        if text in ["repeat", "do it again", "again"]:
            return "REPEAT"

        return None

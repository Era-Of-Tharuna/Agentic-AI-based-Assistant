import json

class IntentAgent:
    def __init__(self, dataset_path="data/intents.json"):
        with open(dataset_path, "r") as f:
            self.intents = json.load(f)

    def classify(self, text):
        for intent, phrases in self.intents.items():
            for phrase in phrases:
                if phrase in text:
                    return intent
        return "UNKNOWN"

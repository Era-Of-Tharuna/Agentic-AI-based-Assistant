class ConfidenceAgent:
    def __init__(self, threshold=0.75):
        self.threshold = threshold

    def evaluate(self, intent, confidence):
        """
        Decide whether to act, ask clarification, or reject
        """
        if intent == "UNKNOWN":
            return {
                "decision": "ASK",
                "message": "I am not sure what you meant. Could you please repeat or rephrase?"
            }

        if confidence >= self.threshold:
            return {
                "decision": "ACT",
                "message": None
            }

        if 0.4 <= confidence < self.threshold:
            return {
                "decision": "ASK",
                "message": f"I think you want to {intent.replace('_', ' ').lower()}. Should I proceed?"
            }

        return {
            "decision": "REJECT",
            "message": "I am not confident enough to perform that action safely."
        }

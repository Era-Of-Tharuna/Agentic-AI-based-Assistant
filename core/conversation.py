import json
import random
from core.llm_interface import LLMInterface

class ConversationAgent:
    def __init__(self, path="data/responses.json"):
        with open(path, "r") as f:
            self.responses = json.load(f)

        self.llm = LLMInterface()

    def reply(self, intent, confidence):
        base_responses = self.responses.get(intent)

        if not base_responses:
            base_responses = self.responses["UNKNOWN"]

        base_text = random.choice(base_responses)

        emotion = self._select_emotion(confidence)

        # LLM-powered paraphrasing
        final_response = self.llm.generate(
            system_prompt="You are a helpful assistant for a user.",
            user_prompt=base_text,
            emotion=emotion
        )

        return final_response

    def _select_emotion(self, confidence):
        if confidence >= 0.8:
            return "friendly"
        elif confidence >= 0.5:
            return "calm"
        else:
            return "supportive"


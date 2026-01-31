class LLMInterface:
    """
    Abstract LLM layer.
    Can later be connected to a real local LLM (Ollama, llama.cpp).
    """

    def generate(self, system_prompt, user_prompt, emotion="neutral"):
        # Placeholder for real LLM
        # Currently returns a styled response
        return self._fallback_response(user_prompt, emotion)

    def _fallback_response(self, text, emotion):
        if emotion == "friendly":
            return f"Alright. {text}"
        elif emotion == "calm":
            return f"Okay. {text}"
        elif emotion == "supportive":
            return f"No problem. {text}"
        else:
            return text

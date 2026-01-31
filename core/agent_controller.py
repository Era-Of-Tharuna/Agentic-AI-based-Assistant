from agents.perception_agent import PerceptionAgent
from agents.intent_agent import IntentAgent
from agents.planner_agent import PlannerAgent
from agents.executor_agent import ExecutorAgent
from core.voice_output import VoiceOutput

class AgentController:
    def __init__(self):
        self.perception = PerceptionAgent()
        self.intent_agent = IntentAgent()
        self.planner = PlannerAgent()
        self.executor = ExecutorAgent()
        self.voice = VoiceOutput()

        self.voice.speak("Agentic Voice Assistant started. I am ready.")

    def run(self):
        self.voice.speak("Listening")
        text = self.perception.listen()

        if not text:
            self.voice.speak("I could not hear you. Please repeat.")
            return

        intent = self.intent_agent.classify(text)
        self.voice.speak(f"I understood intent {intent}")

        plan = self.planner.plan(intent)

        if not plan:
            self.voice.speak("Sorry, I do not know how to do that yet.")
            return

        self.voice.speak("I am executing the task")
        self.executor.execute(plan)

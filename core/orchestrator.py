from agents.confidence_agent import ConfidenceAgent
from core.memory import Memory
from core.conversation import ConversationAgent
from core.voice_output import VoiceOutput

from agents.perception_agent import PerceptionAgent
from agents.reasoning_agent import ReasoningAgent
from agents.planner_agent import PlannerAgent
from agents.executor_agent import ExecutorAgent


class Orchestrator:
    def __init__(self):
        self.confidence_agent = ConfidenceAgent()
        self.memory = Memory()
        self.voice = VoiceOutput()
        self.conversation = ConversationAgent()

        self.perception = PerceptionAgent()
        self.reasoning = ReasoningAgent()
        self.planner = PlannerAgent()
        self.executor = ExecutorAgent()

    def run_cycle(self):
        # Step 1: Listen
        self.voice.speak("I am listening.")
        text = self.perception.listen()

        if not text:
            self.voice.speak("I did not hear anything. Please repeat.")
            return

        # Step 2: Follow-up detection
        followup = self.reasoning.detect_followup(text)

        if followup and self.memory.has_pending_action():
            if followup == "CONFIRM":
                self.voice.speak("Okay, continuing.")
                self.executor.execute(self.memory.last_plan)
                self.memory.clear()
                return

            if followup == "CANCEL":
                self.voice.speak("Action cancelled.")
                self.memory.clear()
                return

            if followup == "REPEAT":
                self.voice.speak("Repeating the last action.")
                self.executor.execute(self.memory.last_plan)
                return

        # Step 3: Normal reasoning
        intent, confidence = self.reasoning.infer(text)

        decision = self.confidence_agent.evaluate(intent, confidence)

        if decision["decision"] == "ASK":
            self.voice.speak(decision["message"])
            self.memory.update(intent=intent)
            self.memory.set_confirmation(True)
            return

        if decision["decision"] == "REJECT":
            self.voice.speak(decision["message"])
            return

        # Step 4: Plan
        plan = self.planner.plan(intent)
        self.memory.update(intent=intent, plan=plan)

        # Step 5: Respond
        response = self.conversation.reply(intent, confidence)
        self.voice.speak(response)

        # Step 6: Execute
        if plan:
            result = self.executor.execute(plan)
            if result:
                if result == "EXIT":
                    self.voice.speak("Goodbye. Take care.")
                    exit()
                else:
                    self.voice.speak(result)

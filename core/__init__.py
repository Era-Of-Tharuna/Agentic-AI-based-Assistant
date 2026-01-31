class Orchestrator:
    def __init__(self):
        self.memory = Memory()
        self.voice = VoiceOutput()
        self.conversation = ConversationAgent()

        self.perception = PerceptionAgent()
        self.reasoning = ReasoningAgent()
        self.planner = PlannerAgent()
        self.executor = ExecutorAgent()
        self.confidence_agent = ConfidenceAgent()

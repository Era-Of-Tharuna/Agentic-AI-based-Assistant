from core.orchestrator import Orchestrator

if __name__ == "__main__":
    print("🤖 Agentic AI Backend Started")
    agent = Orchestrator()

    while True:
        agent.run_cycle()

from tools.system_tools import open_calculator, get_time, exit_assistant
from tools.browser_tools import open_chrome

class ExecutorAgent:
    def execute(self, plan):
        for step in plan:
            if step == "open_browser":
                open_chrome()

            elif step == "open_calculator":
                open_calculator()

            elif step == "tell_time":
                return get_time()

            elif step == "exit":
                return exit_assistant()

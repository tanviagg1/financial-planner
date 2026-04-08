import time
from .base import BaseAgent
from .context import AgentContext


class SequentialPipeline:
    def __init__(self, agents: list[BaseAgent]):
        self.agents = agents

    def run(self, context: AgentContext) -> AgentContext:
        print(f"\nStarting pipeline ({len(self.agents)} agents)\n" + "-" * 40)

        for agent in self.agents:
            print(f"[{agent.name}]")
            start = time.perf_counter()
            context = agent.run(context)
            elapsed = time.perf_counter() - start
            context.timings[agent.name] = elapsed
            print(f"  Done in {elapsed:.2f}s\n")

        print("-" * 40)
        print("Pipeline complete.")
        print("  Timings: " + " → ".join(
            f"{name} ({secs:.2f}s)" for name, secs in context.timings.items()
        ))
        return context

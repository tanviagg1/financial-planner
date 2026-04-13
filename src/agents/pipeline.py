# Import time module to measure how long each agent takes
import time
# Import BaseAgent abstract class that all agents inherit from
from .base import BaseAgent
# Import AgentContext data container that flows through the pipeline
from .context import AgentContext


# Pipeline runner that executes agents sequentially
# Each agent receives context, modifies it, and passes it to the next agent
class SequentialPipeline:
    # Constructor: store list of agents to run
    def __init__(self, agents: list[BaseAgent]):
        # Store the list of agents that will be executed in order
        self.agents = agents

    # Main run method: execute all agents in sequence with same context
    def run(self, context: AgentContext) -> AgentContext:
        # Print header showing how many agents will run
        print(f"\nStarting pipeline ({len(self.agents)} agents)\n" + "-" * 40)

        # For each agent in the pipeline (in the order they were added)
        for agent in self.agents:
            # Print the agent name as a header
            print(f"[{agent.name}]")
            # Record the start time (high-resolution timer)
            start = time.perf_counter()
            # Run the agent's run() method and get back the enriched context
            context = agent.run(context)
            # Calculate how many seconds the agent took
            elapsed = time.perf_counter() - start
            # Store the timing in context for reporting at the end
            context.timings[agent.name] = elapsed
            # Print how long this agent took to execute
            print(f"  Done in {elapsed:.2f}s\n")

        # Print footer
        print("-" * 40)
        print("Pipeline complete.")
        # Print a summary of all agent runtimes (e.g., "DataLoaderAgent (0.06s) → PriceFetcherAgent (1.26s)")
        print("  Timings: " + " → ".join(
            f"{name} ({secs:.2f}s)" for name, secs in context.timings.items()
        ))
        # Return the final context enriched with all agent outputs
        return context

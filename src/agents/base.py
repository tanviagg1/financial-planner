# Import ABC (Abstract Base Class) and abstractmethod decorator
from abc import ABC, abstractmethod
# Import AgentContext data container
from .context import AgentContext


# Abstract base class that all agents inherit from
# This enforces that every agent has a run() method with the same signature
class BaseAgent(ABC):
    # Property that returns the agent's class name (e.g., "DataLoaderAgent")
    # Used by the pipeline to print "[DataLoaderAgent]" before running
    @property
    def name(self) -> str:
        # Return this agent's class name
        return self.__class__.__name__

    # Abstract method that every agent subclass MUST implement
    # 'abstract' means the class that inherits this must define run()
    @abstractmethod
    def run(self, context: AgentContext) -> AgentContext:
        # Takes in context with current state
        # Does some work (load data, fetch prices, run analysis, etc.)
        # Returns the same context object, but enriched with new fields
        pass

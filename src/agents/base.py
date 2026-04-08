from abc import ABC, abstractmethod
from .context import AgentContext


class BaseAgent(ABC):
    @property
    def name(self) -> str:
        return self.__class__.__name__

    @abstractmethod
    def run(self, context: AgentContext) -> AgentContext:
        pass

from abc import ABC, abstractmethod


class LLMGateway(ABC):
    @abstractmethod
    def ask(self, question: str) -> str:
        pass

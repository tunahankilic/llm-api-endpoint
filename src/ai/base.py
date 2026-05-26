from abc import ABC, abstractmethod


class AIPlatform(ABC):

    @abstractmethod
    def chat(self, prompt: str) -> str:
        """Send a chat request to the AI platform and return the response."""
        pass
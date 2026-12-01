
from abc import ABC, abstractmethod


class BaseGenerator(ABC):
    """Common interface for all RAG generation providers."""

    @property
    @abstractmethod
    def provider_name(self) -> str:
        """Return the provider's name."""
        pass

    @abstractmethod
    def generate(self, messages: list[dict]) -> str:
        """
        Generate an answer from chat messages.

        Args:
            messages: Provider-independent system and user messages.

        Returns:
            Generated answer as a string.
        """
        pass

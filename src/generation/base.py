
from abc import ABC, abstractmethod


class BaseGenerator(ABC):
    """Common interface for all RAG generation providers."""

    @property
    @abstractmethod
    def provider_name(self) -> str:
        pass

    def is_available(self) -> bool:
        """Check whether the provider can be used."""
        return True

    @abstractmethod
    def generate(self, messages: list[dict]) -> str:
        pass


import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from .base import BaseGenerator


class OllamaGenerator(BaseGenerator):
    """Local inference provider using the Ollama HTTP API."""

    def __init__(
        self,
        base_url: str,
        model: str,
        timeout: int = 120,
    ):
        if not base_url or not base_url.strip():
            raise ValueError("Ollama base URL cannot be empty.")

        if not model or not model.strip():
            raise ValueError("Ollama model cannot be empty.")

        if timeout <= 0:
            raise ValueError("Timeout must be greater than zero.")

        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout

    @property
    def provider_name(self) -> str:
        return "ollama"

    def is_available(self) -> bool:
        request = Request(
            f"{self.base_url}/api/tags",
            method="GET",
        )

        try:
            with urlopen(request, timeout=5) as response:
                data = json.loads(response.read().decode("utf-8"))

            models = data.get("models", [])

            return any(
                item.get("name", "").split(":")[0] == self.model.split(":")[0]
                for item in models
            )

        except (HTTPError, URLError, TimeoutError, OSError, ValueError):
            return False

    def generate(self, messages: list[dict]) -> str:
        if not messages:
            raise ValueError("Messages cannot be empty.")

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": 0.1,
                "num_predict": 512,
            },
        }

        request = Request(
            f"{self.base_url}/api/chat",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with urlopen(request, timeout=self.timeout) as response:
                data = json.loads(response.read().decode("utf-8"))

        except HTTPError as error:
            raise RuntimeError(
                f"Ollama HTTP error: {error.code}"
            ) from None

        except (URLError, TimeoutError, OSError) as error:
            raise RuntimeError(
                f"Could not connect to Ollama: {error}"
            ) from None

        except (json.JSONDecodeError, UnicodeDecodeError):
            raise RuntimeError(
                "Ollama returned invalid JSON."
            ) from None

        try:
            answer = data["message"]["content"]
        except (KeyError, TypeError):
            raise RuntimeError(
                "Ollama returned an unexpected response format."
            ) from None

        if not isinstance(answer, str) or not answer.strip():
            raise RuntimeError("Ollama returned an empty answer.")

        return answer.strip()

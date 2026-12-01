
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from .base import BaseGenerator


class HostedGenerator(BaseGenerator):
    """Generator for OpenAI-compatible hosted inference APIs."""

    def __init__(
        self,
        base_url: str,
        model: str,
        api_key_env: str = "RAG_HOSTED_API_KEY",
        timeout: int = 60,
    ):
        if not base_url or not base_url.strip():
            raise ValueError("Hosted API base URL cannot be empty.")

        if not model or not model.strip():
            raise ValueError("Hosted model name cannot be empty.")

        if timeout <= 0:
            raise ValueError("Timeout must be greater than zero.")

        self.base_url = base_url.rstrip("/")
        self.model = model
        self.api_key_env = api_key_env
        self.timeout = timeout

    @property
    def provider_name(self) -> str:
        return "hosted"

    def generate(self, messages: list[dict]) -> str:
        if not messages:
            raise ValueError("Messages cannot be empty.")

        endpoint = f"{self.base_url}/chat/completions"

        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.1,
            "max_tokens": 512,
        }

        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "rag-evalgate/1.0",
        }
        api_key = os.getenv(self.api_key_env)

        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"

        request = Request(
            endpoint,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )

        try:
            with urlopen(request, timeout=self.timeout) as response:
                response_data = json.loads(
                    response.read().decode("utf-8")
                )

        except HTTPError as error:
            raise RuntimeError(
                f"Hosted inference HTTP error: {error.code}"
            ) from None

        except URLError as error:
            raise RuntimeError(
                f"Could not connect to hosted inference: {error.reason}"
            ) from None

        except TimeoutError:
            raise RuntimeError("Hosted inference request timed out.") from None

        try:
            answer = response_data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError):
            raise RuntimeError(
                "Hosted inference returned an unexpected response format."
            ) from None

        if not isinstance(answer, str) or not answer.strip():
            raise RuntimeError("Hosted inference returned an empty answer.")

        return answer.strip()

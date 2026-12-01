
from .base import BaseGenerator
from .hosted import HostedGenerator
from .local import OllamaGenerator


class GenerationRouter:
    """Selects local or hosted inference using configuration."""

    def __init__(
        self,
        config: dict,
        local_generator: BaseGenerator | None = None,
        hosted_generator: BaseGenerator | None = None,
    ):
        self.config = config
        self.last_provider = None
        if config["local"]["enabled"] and local_generator is None:
            local_config = config["local"]

            if local_config["provider"] == "ollama":
                local_generator = OllamaGenerator(
                    base_url=local_config["base_url"],
                    model=local_config["model"],
                    timeout=local_config.get("timeout", 120),
                )
            else:
                raise ValueError(
                    f"Unsupported local provider: "
                    f"{local_config['provider']}"
                )

        if hosted_generator is None:
            hosted_config = config["hosted"]

            if not hosted_config.get("enabled", False):
                raise ValueError("Hosted inference is disabled.")

            hosted_generator = HostedGenerator(
                base_url=hosted_config["base_url"],
                model=hosted_config["model"],
                api_key_env=hosted_config.get(
                    "api_key_env", "RAG_HOSTED_API_KEY"
                ),
                timeout=hosted_config.get("timeout", 60),
            )

        self.local_generator = local_generator
        self.hosted_generator = hosted_generator

    def generate(self, messages: list[dict]) -> str:
        if not messages:
            raise ValueError("Messages cannot be empty.")

        self.last_provider = None
        provider = self.config["provider"]

        if provider == "hosted":
            answer = self.hosted_generator.generate(messages)
            self.last_provider = self.hosted_generator.provider_name
            return answer

        if provider == "local":
            return self._generate_local(messages, allow_fallback=False)

        if provider == "auto":
            if self.config["local"]["enabled"]:
                return self._generate_local(
                    messages,
                    allow_fallback=self.config["fallback_to_hosted"],
                )

            answer = self.hosted_generator.generate(messages)
            self.last_provider = self.hosted_generator.provider_name
            return answer

        raise ValueError(f"Unsupported provider: {provider}")
    
    def _generate_local(
        self,
        messages: list[dict],
        allow_fallback: bool,
    ) -> str:
        local = self.local_generator

        if not self.config["local"]["enabled"] or local is None:
            return self._fallback_or_raise(
                messages,
                allow_fallback,
                "Local inference is not configured.",
            )

        if not local.is_available():
            return self._fallback_or_raise(
                messages,
                allow_fallback,
                "Local inference is unavailable.",
            )

        try:
            answer = local.generate(messages)
            self.last_provider = local.provider_name
            return answer
        except Exception as error:
            return self._fallback_or_raise(
                messages,
                allow_fallback,
                f"Local inference failed: {error}",
            )

    def _fallback_or_raise(
        self,
        messages: list[dict],
        allow_fallback: bool,
        reason: str,
    ) -> str:
        if not allow_fallback:
            raise RuntimeError(reason)

        answer = self.hosted_generator.generate(messages)
        self.last_provider = self.hosted_generator.provider_name
        return answer

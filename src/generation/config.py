
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_FILE = PROJECT_ROOT / "configs" / "generation.json"


def load_generation_config() -> dict:
    if not CONFIG_FILE.exists():
        raise FileNotFoundError(
            f"Generation configuration not found: {CONFIG_FILE}"
        )

    with CONFIG_FILE.open("r", encoding="utf-8") as file:
        config = json.load(file)

    provider = config.get("provider")

    if provider not in {"auto", "local", "hosted"}:
        raise ValueError(f"Unsupported generation provider: {provider}")

    if not isinstance(config.get("fallback_to_hosted"), bool):
        raise ValueError("fallback_to_hosted must be true or false.")

    if not isinstance(config.get("local", {}).get("enabled"), bool):
        raise ValueError("local.enabled must be true or false.")

    if not isinstance(config.get("hosted", {}).get("enabled"), bool):
        raise ValueError("hosted.enabled must be true or false.")

    return config

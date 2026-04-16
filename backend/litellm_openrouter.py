"""LiteLLM + OpenRouter wiring shared by Alex agents (Lambdas and local runs)."""

from __future__ import annotations

import os

from agents.extensions.models.litellm_model import LitellmModel


def create_litellm_model() -> LitellmModel:
    """Return a LitellmModel backed by OpenRouter (requires OPENROUTER_API_KEY)."""
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError(
            "OPENROUTER_API_KEY is not set. Add it to Lambda environment variables or .env."
        )
    os.environ["OPENROUTER_API_KEY"] = api_key
    model_id = os.getenv("OPENROUTER_MODEL", "openrouter/openai/gpt-4o-mini")
    return LitellmModel(model=model_id)

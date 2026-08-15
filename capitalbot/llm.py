from __future__ import annotations

import json
from abc import ABC, abstractmethod

import requests
from openai import OpenAI

from capitalbot.config import Settings
from capitalbot.knowledge import fallback_response


class BaseProvider(ABC):
    @abstractmethod
    def generate(self, messages: list[dict]) -> str:
        pass


class FallbackProvider(BaseProvider):
    def generate(self, messages: list[dict]) -> str:
        last_user_message = ""
        for message in reversed(messages):
            if message.get("role") == "user":
                last_user_message = message.get("content", "")
                break
        return fallback_response(last_user_message or "ajuda geral")


class OpenAIProvider(BaseProvider):
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model

    def generate(self, messages: list[dict]) -> str:
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY não configurada.")

        client = OpenAI(api_key=self.api_key)
        response = client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.7,
            max_tokens=500,
        )
        return response.choices[0].message.content.strip()


class OllamaProvider(BaseProvider):
    def __init__(self, base_url: str, model: str):
        self.base_url = base_url.rstrip("/")
        self.model = model

    def generate(self, messages: list[dict]) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
        }

        response = requests.post(
            f"{self.base_url}/api/chat",
            data=json.dumps(payload),
            timeout=60,
        )

        if response.status_code != 200:
            raise RuntimeError(f"Erro ao chamar Ollama: {response.text}")

        result = response.json()
        return result["message"]["content"].strip()


def build_provider(settings: Settings | None = None) -> BaseProvider:
    settings = settings or Settings()

    if settings.llm_provider == "openai" and settings.has_openai_key:
        return OpenAIProvider(settings.openai_api_key, settings.openai_model)

    if settings.llm_provider == "ollama":
        return OllamaProvider(settings.ollama_base_url, settings.llm_model)

    return FallbackProvider()
from capitalbot.config import Settings
from capitalbot.llm import build_provider
from capitalbot.prompts import build_system_prompt, build_user_prompt


class CapitalBot:
    def __init__(self, settings: Settings | None = None, provider=None, max_history: int | None = None):
        self.settings = settings or Settings()
        self.provider = provider or build_provider(self.settings)
        self.max_history = max_history or self.settings.max_history
        self.conversation: list[dict] = []

    def ask(self, user_message: str) -> str:
        if not user_message or not user_message.strip():
            return "Posso te ajudar com orientação universitária. Me diga qual dúvida você tem."

        recent_history = self.conversation[-self.max_history:]

        messages = [
            {"role": "system", "content": build_system_prompt()},
            *recent_history,
            {"role": "user", "content": build_user_prompt(user_message, recent_history)},
        ]

        try:
            answer = self.provider.generate(messages)
        except Exception:
            fallback_provider = build_provider(Settings(llm_provider="fallback"))
            answer = fallback_provider.generate(messages)

        self.conversation.append({"role": "user", "content": user_message})
        self.conversation.append({"role": "assistant", "content": answer})

        return answer
import os
from abc import ABC, abstractmethod
from llm import ask as gemini_ask          # your Day 9 helper


class LLMProvider(ABC):
    @abstractmethod
    def generate(self, prompt: str, system: str | None = None, temperature: float = 0.2) -> str:
        ...


class GeminiProvider(LLMProvider):
    def generate(self, prompt, system=None, temperature=0.2):
        return gemini_ask(prompt, system=system, temperature=temperature)


class AzureOpenAIProvider(LLMProvider):
    def generate(self, prompt, system=None, temperature=0.2):
        raise NotImplementedError("Fill in with the AzureOpenAI call from the lesson")


class BedrockProvider(LLMProvider):
    def generate(self, prompt, system=None, temperature=0.2):
        raise NotImplementedError("Fill in with the Bedrock converse call from the lesson")


def get_provider() -> LLMProvider:
    name = os.getenv("LLM_PROVIDER", "gemini").lower()
    providers = {"gemini": GeminiProvider, "azure": AzureOpenAIProvider, "bedrock": BedrockProvider}
    if name not in providers:
        raise ValueError(f"Unknown provider: {name}")
    return providers[name]()


if __name__ == "__main__":
    llm = get_provider()
    print(llm.generate("Say hello in one sentence."))
from abc import ABC, abstractmethod

class BaseLLMProvider(ABC):
    """Abstract Base Class for LLM Providers (Gemini, Groq, Ollama)."""

    @abstractmethod
    def generate_answer(self, system_prompt: str, user_prompt: str, api_key: str = None, images: list = None) -> str:
        """Generates a text completion response given system and user prompts, optionally using custom API key and images."""
        pass

    def generate_answer_stream(self, system_prompt: str, user_prompt: str, api_key: str = None, images: list = None):
        """Yields text chunks for streaming responses. Defaults to yielding the full answer at once."""
        answer = self.generate_answer(system_prompt=system_prompt, user_prompt=user_prompt, api_key=api_key, images=images)
        if answer:
            yield answer

    @property
    @abstractmethod
    def provider_name(self) -> str:
        """Returns the provider name."""
        pass

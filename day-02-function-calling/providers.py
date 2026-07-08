import os


# CHANGE ONLY THIS LINE TO SWITCH PROVIDERS
# Options: "gemini", "openrouter", "ollama"
PROVIDER = "gemini"


PROVIDERS = {
    "gemini": {
        "api_key_env": "GOOGLE_API_KEY",
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "model": "gemini-2.5-flash",
    },
    "openrouter": {
        "api_key_env": "OPENROUTER_API_KEY",
        "base_url": "https://openrouter.ai/api/v1",
        "model": "openai/gpt-oss-20b:free",
    },
    "ollama": {
        "api_key": "ollama",
        "base_url": "http://localhost:11434/v1",
        "model": "llama3.2:3b",
    },
}


def get_provider(name: str) -> dict:
    if name not in PROVIDERS:
        raise ValueError(f"Unknown provider: {name}")

    provider = PROVIDERS[name].copy()
    api_key_env = provider.pop("api_key_env", None)
    if api_key_env:
        provider["api_key"] = os.getenv(api_key_env)

    return provider

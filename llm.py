import os

from dotenv import load_dotenv

load_dotenv()  # reads .env into environment variables


def ask(system: str, question: str) -> str:
    """Send a question to the LLM chosen in .env and return its text answer."""
    provider = os.getenv("LLM_PROVIDER", "ollama")
    if provider == "ollama":
        return _ask_ollama(system, question)
    if provider == "anthropic":
        return _ask_anthropic(system, question)
    if provider == "groq":
        return _ask_groq(system, question)
    raise ValueError(f"Unknown LLM_PROVIDER: {provider}")


def _ask_ollama(system: str, question: str) -> str:
    import ollama

    client = ollama.Client(host=os.getenv("OLLAMA_HOST", "http://localhost:11434"))
    response = client.chat(
        model=os.getenv("OLLAMA_MODEL", "qwen2.5:3b"),
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": question},
        ],
    )
    return response["message"]["content"]


def _ask_anthropic(system: str, question: str) -> str:
    import anthropic

    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
    response = client.messages.create(
        model=os.getenv("ANTHROPIC_MODEL", "claude-haiku-5-5"),
        max_tokens=4096,
        system=system,
        messages=[{"role": "user", "content": question}],
    )
    return "".join(block.text for block in response.content if block.type == "text")


def _ask_groq(system: str, question: str) -> str:
    import groq

    client = groq.Groq()  # reads GROQ_API_KEY from the environment
    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": question},
        ],
    )
    return response.choices[0].message.content or ""
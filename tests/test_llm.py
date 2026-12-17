import pytest

import llm


def test_unknown_provider_raises(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "nope")
    with pytest.raises(ValueError):
        llm.ask("system", "question")


def test_ollama_is_the_default(monkeypatch):
    monkeypatch.delenv("LLM_PROVIDER", raising=False)
    monkeypatch.setattr(llm, "_ask_ollama", lambda system, question: "from ollama")
    assert llm.ask("system", "question") == "from ollama"


def test_anthropic_provider_is_used(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "anthropic")
    monkeypatch.setattr(llm, "_ask_anthropic", lambda system, question: "from claude")
    assert llm.ask("system", "question") == "from claude"


def test_groq_provider_is_used(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "groq")
    monkeypatch.setattr(llm, "_ask_groq", lambda system, question: "from groq")
    assert llm.ask("system", "question") == "from groq"

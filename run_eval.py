import json
import os
from pathlib import Path

from llm import ask
from main import SYSTEM_PROMPT


def check(answer: str, case: dict) -> list[str]:
    """Return the problems found in an answer. An empty list means it passed."""
    text = answer.lower()
    problems = []
    for group in case.get("must_include", []):
        options = group if isinstance(group, list) else [group]
        if not any(option.lower() in text for option in options):
            problems.append("missing " + " / ".join(options))
    for word in case.get("must_not_include", []):
        if word.lower() in text:
            problems.append(f"should not mention '{word}'")
    return problems


def main() -> None:
    cases = json.loads(Path("evals.json").read_text(encoding="utf-8"))
    provider = os.getenv("LLM_PROVIDER", "ollama")
    model = os.getenv("OLLAMA_MODEL" if provider == "ollama" else "ANTHROPIC_MODEL")
    print(f"Running {len(cases)} evals with {provider} / {model}\n")

    passed = 0
    for i, case in enumerate(cases, start=1):
        answer = ask(SYSTEM_PROMPT, case["question"])
        problems = check(answer, case)
        if problems:
            print(f"[{i:2}] FAIL  {case['question']}")
            print(f"      problems: {'; '.join(problems)}")
            print(f"      answer:   {answer.strip()}")
        else:
            passed += 1
            print(f"[{i:2}] PASS  {case['question']}")

    print(f"\nScore: {passed}/{len(cases)} ({passed / len(cases):.0%})")


if __name__ == "__main__":
    main()
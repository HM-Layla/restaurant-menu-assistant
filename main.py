from pathlib import Path

from llm import ask

MENU = Path("menu.txt").read_text(encoding="utf-8")

SYSTEM_PROMPT = f"""You are the friendly assistant of a restaurant.
Answer customers' questions using ONLY the menu below.
If the answer is not in the menu, say you don't know and suggest calling the restaurant.
Keep answers short.

<menu>
{MENU}
</menu>"""


def main() -> None:
    print("Menu assistant - type 'quit' to exit.")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"quit", "exit"}:
            break
        if not question:
            continue
        answer = ask(SYSTEM_PROMPT, question)
        print(f"Assistant: {answer}")


if __name__ == "__main__":
    main()
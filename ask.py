import os
import sys

from config import openai_client
from prompting import INSTRUCTIONS, build_input
from search_tools import hybrid_search


def answer(question: str, top: int = 4) -> tuple[str, list[dict]]:
    results = hybrid_search(question, top=top)
    response = openai_client().responses.create(
        model=os.environ["MODEL_DEPLOYMENT"],
        instructions=INSTRUCTIONS,
        input=build_input(question, results),
        max_output_tokens=1000,
    )
    text = response.output_text or "(Empty answer. The model may have run out of tokens.)"
    return text, results


def ask_once(question: str) -> None:
    text, results = answer(question)
    print("\n" + text)
    print("\nSources:")
    for number, result in enumerate(results, start=1):
        print(f"  [{number}] {result['source']} (part {result['chunk_number']})")


def main() -> None:
    if len(sys.argv) > 1:
        ask_once(" ".join(sys.argv[1:]))
        return
    print("Ask about your notes. Type 'exit' to stop.")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit"}:
            break
        if question:
            ask_once(question)


if __name__ == "__main__":
    main()
from prompting import INSTRUCTIONS, build_input

RESULTS = [
    {"source": "a.txt", "chunk_number": 0, "content": "First passage."},
    {"source": "b.txt", "chunk_number": 3, "content": "Second passage."},
]


def test_sources_are_numbered_from_one():
    text = build_input("What is it?", RESULTS)
    assert "[1] (a.txt, part 0)" in text
    assert "[2] (b.txt, part 3)" in text


def test_question_comes_after_the_sources():
    text = build_input("What is it?", RESULTS)
    assert text.index("Second passage.") < text.index("Question: What is it?")


def test_instructions_require_sources_and_a_fallback():
    assert "only the numbered sources" in INSTRUCTIONS
    assert "I could not find that in your notes." in INSTRUCTIONS
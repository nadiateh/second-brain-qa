from chunking import split_into_chunks


def test_empty_text_gives_no_chunks():
    assert split_into_chunks("") == []
    assert split_into_chunks("   \n\n  ") == []


def test_short_text_is_one_chunk():
    assert split_into_chunks("Hello world.") == ["Hello world."]


def test_long_text_is_split_into_bounded_chunks():
    text = "\n\n".join(f"Sentence number {i} is here." for i in range(200))
    chunks = split_into_chunks(text, max_chars=300, overlap=50)
    assert len(chunks) > 1
    assert all(len(chunk) <= 300 + 50 + 1 for chunk in chunks)


def test_chunks_overlap():
    text = "\n\n".join(f"Paragraph {i} " + "word " * 30 for i in range(20))
    chunks = split_into_chunks(text, max_chars=300, overlap=50)
    assert chunks[1].startswith(chunks[0][-50:].strip())


def test_a_huge_paragraph_is_cut():
    chunks = split_into_chunks("x" * 5000, max_chars=800, overlap=100)
    assert len(chunks) >= 6
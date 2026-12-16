from pathlib import Path

from pypdf import PdfReader


def read_text(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        reader = PdfReader(str(path))
        return "\n\n".join(page.extract_text() or "" for page in reader.pages)
    return path.read_text(encoding="utf-8", errors="ignore")


def split_into_chunks(text: str, max_chars: int = 800, overlap: int = 100) -> list[str]:
    # 1. Break the text into pieces no longer than max_chars, along paragraph lines.
    pieces: list[str] = []
    for paragraph in text.split("\n\n"):
        paragraph = " ".join(paragraph.split())
        while len(paragraph) > max_chars:
            pieces.append(paragraph[:max_chars])
            paragraph = paragraph[max_chars:]
        if paragraph:
            pieces.append(paragraph)

    # 2. Join pieces into chunks, starting each new chunk with the end of the last one.
    chunks: list[str] = []
    current = ""
    for piece in pieces:
        if current and len(current) + len(piece) + 1 > max_chars:
            chunks.append(current)
            current = (current[-overlap:] + " " + piece).strip()
        else:
            current = (current + " " + piece).strip()
    if current:
        chunks.append(current)
    return chunks
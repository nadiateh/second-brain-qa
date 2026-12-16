import hashlib
import re
from pathlib import Path

from azure.search.documents import SearchClient

from chunking import read_text, split_into_chunks
from config import EMBEDDING_DEPLOYMENT, INDEX_NAME, SEARCH_ENDPOINT, credential, embeddings_client
DOCS_DIR = Path("my_docs")
SUPPORTED = {".txt", ".md", ".pdf"}
BATCH = 16


def embed(client, texts: list[str]) -> list[list[float]]:
    response = client.embeddings.create(model=EMBEDDING_DEPLOYMENT, input=texts)
    return [item.embedding for item in response.data]


def main() -> None:
    files = sorted(p for p in DOCS_DIR.rglob("*") if p.is_file() and p.suffix.lower() in SUPPORTED)
    if not files:
        raise SystemExit(f"No .txt, .md or .pdf files found in {DOCS_DIR}/")

    client = embeddings_client()
    search = SearchClient(SEARCH_ENDPOINT, INDEX_NAME, credential)
    total = 0

    for path in files:
        chunks = split_into_chunks(read_text(path))
        if not chunks:
            print(f"Skipped {path.name}: no text found (a scanned PDF?)")
            continue

        digest = hashlib.sha1(str(path).encode()).hexdigest()[:8]
        slug = re.sub(r"[^A-Za-z0-9_-]", "-", path.stem)[:40]

        for start in range(0, len(chunks), BATCH):
            batch = chunks[start : start + BATCH]
            vectors = embed(client, batch)
            documents = [
                {
                    "id": f"{slug}-{digest}-{start + offset}",
                    "content": text,
                    "source": path.name,
                    "chunk_number": start + offset,
                    "content_vector": vector,
                }
                for offset, (text, vector) in enumerate(zip(batch, vectors))
            ]
            results = search.upload_documents(documents)
            failed = [r.key for r in results if not r.succeeded]
            if failed:
                raise SystemExit(f"Upload failed for: {failed}")
            total += len(documents)

        print(f"{path.name}: {len(chunks)} chunks")

    print(f"Done. {total} chunks uploaded.")


if __name__ == "__main__":
    main()
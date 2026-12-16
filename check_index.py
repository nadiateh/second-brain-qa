import sys

from azure.search.documents import SearchClient

from config import INDEX_NAME, SEARCH_ENDPOINT, credential

query = " ".join(sys.argv[1:]) or "*"
search = SearchClient(SEARCH_ENDPOINT, INDEX_NAME, credential)

print("Documents in index:", search.get_document_count())
for result in search.search(search_text=query, top=3, select=["source", "chunk_number", "content"]):
    print(f"[{result['source']} #{result['chunk_number']}] score={result['@search.score']:.2f}")
    print("  ", result["content"][:200].replace("\n", " "), "\n")
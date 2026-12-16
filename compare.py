import sys

from search_tools import hybrid_search, keyword_search, vector_search

question = " ".join(sys.argv[1:]) or "What does a 401 status code mean?"
print("Question:", question)

for name, search in [("KEYWORD", keyword_search), ("VECTOR", vector_search), ("HYBRID", hybrid_search)]:
    print(f"\n=== {name} ===")
    for result in search(question):
        snippet = result["content"][:110].replace("\n", " ")
        print(f"  {result['@search.score']:.3f}  {result['source']} #{result['chunk_number']}: {snippet}")
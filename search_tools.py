from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery

from config import EMBEDDING_DEPLOYMENT, INDEX_NAME, SEARCH_ENDPOINT, credential, embeddings_client

FIELDS = ["source", "chunk_number", "content"]

_search = SearchClient(SEARCH_ENDPOINT, INDEX_NAME, credential)
_embedder = embeddings_client()


def embed_query(text: str) -> list[float]:
    response = _embedder.embeddings.create(model=EMBEDDING_DEPLOYMENT, input=[text])
    return response.data[0].embedding


def keyword_search(question: str, top: int = 3) -> list[dict]:
    return list(_search.search(search_text=question, top=top, select=FIELDS))


def vector_search(question: str, top: int = 3) -> list[dict]:
    query = VectorizedQuery(
        vector=embed_query(question), k_nearest_neighbors=top, fields="content_vector"
    )
    return list(_search.search(search_text=None, vector_queries=[query], top=top, select=FIELDS))


def hybrid_search(question: str, top: int = 3) -> list[dict]:
    query = VectorizedQuery(
        vector=embed_query(question), k_nearest_neighbors=20, fields="content_vector"
    )
    return list(_search.search(search_text=question, vector_queries=[query], top=top, select=FIELDS))
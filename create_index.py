from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    HnswAlgorithmConfiguration,
    SearchableField,
    SearchField,
    SearchFieldDataType,
    SearchIndex,
    SimpleField,
    VectorSearch,
    VectorSearchProfile,
)

from config import EMBEDDING_DIMENSIONS, INDEX_NAME, SEARCH_ENDPOINT, credential

fields = [
    SimpleField(name="id", type=SearchFieldDataType.String, key=True),
    SearchableField(name="content", type=SearchFieldDataType.String),
    SimpleField(name="source", type=SearchFieldDataType.String, filterable=True, facetable=True),
    SimpleField(name="chunk_number", type=SearchFieldDataType.Int32, filterable=True, sortable=True),
    SearchField(
        name="content_vector",
        type=SearchFieldDataType.Collection(SearchFieldDataType.Single),
        searchable=True,
        vector_search_dimensions=EMBEDDING_DIMENSIONS,
        vector_search_profile_name="vector-profile",
    ),
]

vector_search = VectorSearch(
    algorithms=[HnswAlgorithmConfiguration(name="hnsw")],
    profiles=[VectorSearchProfile(name="vector-profile", algorithm_configuration_name="hnsw")],
)

index = SearchIndex(name=INDEX_NAME, fields=fields, vector_search=vector_search)
SearchIndexClient(SEARCH_ENDPOINT, credential).create_or_update_index(index)
print(f"Index '{INDEX_NAME}' is ready.")
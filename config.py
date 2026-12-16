import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def need(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise SystemExit(f"Missing {name} in your .env file")
    return value


credential = DefaultAzureCredential()
SEARCH_ENDPOINT = need("SEARCH_ENDPOINT")
INDEX_NAME = os.getenv("SEARCH_INDEX", "second-brain")
EMBEDDING_DEPLOYMENT = need("EMBEDDING_DEPLOYMENT")
EMBEDDING_DIMENSIONS = 1536


def openai_client():
    project = AIProjectClient(endpoint=need("FOUNDRY_PROJECT_ENDPOINT"), credential=credential)
    return project.get_openai_client()

def embeddings_client() -> OpenAI:
    """A client for the embeddings API, built from your project endpoint."""
    project_endpoint = need("FOUNDRY_PROJECT_ENDPOINT")
    resource_address = project_endpoint.split("/api/projects")[0].rstrip("/")
    token_provider = get_bearer_token_provider(credential, "https://ai.azure.com/.default")
    return OpenAI(base_url=f"{resource_address}/openai/v1/", api_key=token_provider)
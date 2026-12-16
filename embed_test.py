import openai

from config import EMBEDDING_DEPLOYMENT, embeddings_client

client = embeddings_client()
print("Using deployment name:", repr(EMBEDDING_DEPLOYMENT))
try:
    result = client.embeddings.create(model=EMBEDDING_DEPLOYMENT, input=["hello"])
    print("OK. Vector length:", len(result.data[0].embedding))
except openai.NotFoundError as error:
    print("404 from the service:", error.response.text)
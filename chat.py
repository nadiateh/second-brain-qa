import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()

project = AIProjectClient(
    endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
client = project.get_openai_client()

response = client.responses.create(
    model=os.environ["MODEL_DEPLOYMENT"],
    instructions="You are a patient study assistant. Answer in three sentences or fewer.",
    input="Explain what a REST API is to a beginner.",
    max_output_tokens=300,
)
print(response.output_text)
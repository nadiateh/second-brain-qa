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

INSTRUCTIONS = "You are a patient study assistant. Be concise."
previous_id = None

print("Type a question, or 'exit' to stop.")
while True:
    question = input("You: ").strip()
    if question.lower() in {"exit", "quit"}:
        break
    if not question:
        continue
    options = {}
    if previous_id is not None:
        options["previous_response_id"] = previous_id

    response = client.responses.create(
        model=os.environ["MODEL_DEPLOYMENT"],
        instructions=INSTRUCTIONS,
        input=question,
        max_output_tokens=400,
        **options,
    )
    previous_id = response.id
    previous_id = response.id
    print("AI:", response.output_text, "\n")
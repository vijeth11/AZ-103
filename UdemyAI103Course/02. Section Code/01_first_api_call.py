from openai import OpenAI

#endpoint = "https://foundry-dev-eus-01.services.ai.azure.com/openai/v1"
endpoint = "http://localhost:20128/v1"
deployment_name = "gpt-5.4"
#omnirouter api key
api_key = "sk-022a793089198efe-af4823-fa3517c9"

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

response = client.responses.create(
    model=deployment_name,
    input="What are the three main benefits of using managed AI endpoints in the cloud?",
)

print(f"answer: {response.output_text}")

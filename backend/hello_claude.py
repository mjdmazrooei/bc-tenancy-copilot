from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()            # loads ANTHROPIC_API_KEY from .env
client = Anthropic()     # picks up the key automatically

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=300,
    messages=[{"role": "user",
               "content": "In 3 sentences, what does the BC Residential Tenancy Branch do?"}],
)

print(response.content[0].text)
print("input tokens:", response.usage.input_tokens)
print("output tokens:", response.usage.output_tokens)

from anthropic import Anthropic

from dotenv import load_dotenv


load_dotenv()

client = Anthropic()
response = client.messages.create(model="claude-sonnet-5-6", max_tokens=200, messages=[{"role": "user", "content": "Hello!"}])
for block in response.content:
    if block.type == "text":
        print(block.text)

print(response.stop_reason)
print(response.usage)
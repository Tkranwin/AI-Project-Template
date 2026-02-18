import sys
from anthropic import Anthropic

client = Anthropic()

question = sys.argv[1]

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": question}
    ]
)

print(response.content[0].text)
import httpx
import os

# Grab your API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")

# Make a simple GET request to OpenAI's models endpoint
r = httpx.get(
    "https://api.openai.com/v1/models",
    headers={"Authorization": f"Bearer {api_key}"}
)

print("Status code:", r.status_code)
print("Response snippet:", r.text[:200])

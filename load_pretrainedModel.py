import os
from dotenv import load_dotenv
from google import genai

# helps load enviornment variables from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")

client = genai.Client(api_key = api_key)

model_name = "gemini-3.5-flash-lite"

print("Gemini client intialized successfully")
print("Selected model", model_name)

# test whether gemini is accessible
response = client.models.generate_content(
    model = model_name,
    contents = "Reply with exactly: Connection successful"
)

print("Gemini response: ", response.text)
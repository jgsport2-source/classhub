from openai import OpenAI
from dotenv import load_dotenv
import os, sys

# Load environment variables from .env file
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("OPENAI_API_KEY is not set. See step 3.")
    sys.exit(1)

client = OpenAI(api_key=api_key)

try:
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
    messages=[
        {"role":"system","content":"You are helpful and brief."},
        {"role":"user","content":"Summarize DevOps in one sentence."}
    ]
    )
    answer = resp.choices[0].message.content
    print(answer)
except Exception as e:
    print(f"Error: {e}")
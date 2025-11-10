import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")

# Check if API key is set
if not api_key:
    print("ERROR: OPENAI_API_KEY is not set!")
    print("\nTo fix this:")
    print("1. Create a file named '.env' in this folder")
    print("2. Add this line to the .env file: OPENAI_API_KEY=your_api_key_here")
    print("3. Get your API key from: https://platform.openai.com/api-keys")
    exit(1)

client = OpenAI(api_key=api_key)

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": "Write a one-sentence bedtime story about a unicorn."}
    ]
)

print(response.choices[0].message.content)
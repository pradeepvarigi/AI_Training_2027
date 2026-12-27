# Step 1: Import the required libraries
from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import os

# Step 2: Load configuration from the .env file
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

# Step 3: Create a client to communicate with the AI model
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# Step 4: Send a question to the AI model
response = client.chat.completions.create(
    model=os.getenv("MODEL_NAME"),
    messages=[
        {
            "role": "user",
            "content": "What is artificial intelligence?"
        }
    ]
)

# Step 5: Display the response
print(response.choices[0].message.content)
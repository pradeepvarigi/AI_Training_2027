# Step 1: Import the required libraries
from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import os

# Step 2: Load configuration from the .env file
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

# Step 3: Create a client to communicate with NVIDIA
client = OpenAI(
    base_url=os.getenv("NVIDIA_BASE_URL"),
    api_key=os.getenv("NVIDIA_API_KEY")
)

# Step 4: Send a question to the AI model
response = client.chat.completions.create(
    model=os.getenv("NVIDIA_MODEL_NAME"),
    messages=[
        {
            "role": "user",
            "content": "can i have the geography of india"
        }
    ],
    temperature=1,
    top_p=1,
    max_tokens=1024,
    reasoning_effort="high",
    stream=False
)

# Step 5: Display the response
print(response.choices[0].message.content)
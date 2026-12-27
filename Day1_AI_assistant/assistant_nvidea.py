# Step 1: Import the required libraries
from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import os

# Step 2: Load configuration from the .env file
load_dotenv(Path(__file__).resolve().parent.parent / ".env")
# Step 3: Create a client to communicate with the AI model
client = OpenAI(
    base_url=os.getenv("NVIDIA_BASE_URL"),
    api_key=os.getenv("NVIDIA_API_KEY")
)
print("=" * 40)
print("My slef Pradeep your AI How can i help you today")
print("=" * 40)

while True:
    user_input=input("\n human:")
    if user_input.lower=="quit":
        print("\nAI: have a nice day good bye ")
        break
    response=client.chat.completions.create(
        model=os.getenv("NVIDIA_MODEL_NAME"),
        messages=[
            {
                "role":"user",
                "content":user_input

            }
        ] 
    )
    print("\nAI :", response.choices[0].message.content)
from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import os

# Load configuration
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

# Create AI client
client = OpenAI(
    base_url=os.getenv("NVIDIA_BASE_URL"),
    api_key=os.getenv("NVIDIA_API_KEY")
)

print("=" * 40)
print("      My AI Assistant")
print("=" * 40)
messages = [
    {
        "role": "system",
        "content": "You are a friendly AI teacher. Explain every concept in simple language with real-life examples."
    }
]

while True:

    user_input = input("\nYou : ")
    # Save the user's message
    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    if user_input.lower() == "quit":
        print("\nAI  : Goodbye! Have a great day.")
        break

    response = client.chat.completions.create(
        model=os.getenv("NVIDIA_MODEL_NAME"),
        messages=messages
    )

    ai_reply = response.choices[0].message.content

    print("\nAI :", ai_reply)

    # Save the AI's reply
    messages.append(
        {
            "role": "assistant",
            "content": ai_reply
        }
    )

    

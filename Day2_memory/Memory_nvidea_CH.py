# this file is mainly created 

from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import os

# Step 2: Load configuration from the .env file
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

client = OpenAI(
    base_url=os.getenv("NVIDIA_BASE_URL"),
    api_key=os.getenv("NVIDIA_API_KEY")
)

print("AI Assistant with memory")
# Store the conversation
messages = []
while True:
    user_input = input("\nYou: ").strip()
    if not user_input:
        continue
    if user_input.lower() == "quit":
        print("\n AI: good bye have a nice day")
        break

    messages.append({"role": "user", "content": user_input})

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
# Lets modify this code
    """
    print("\n---------- Conversation History ----------")

    for message in messages:
        print(message)

    print("------------------------------------------")
    """
    print("\n========== Conversation History ==========")

    for message in messages:
        print(f"{message['role'].title()} : {message['content']}")

    print("==========================================")
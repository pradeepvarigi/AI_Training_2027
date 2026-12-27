from openai import APIError, APIStatusError, OpenAI
from dotenv import load_dotenv
import os
from pathlib import Path
from tool_manager import execute_tool


# Load configuration
load_dotenv()

# Create AI client
client = OpenAI(
    base_url=os.getenv("NVIDIA_BASE_URL"),
    api_key=os.getenv("NVIDIA_API_KEY")
)

print("=" * 40)
print("      My AI Assistant")
print("=" * 40)

roles = {
    "1": "You are a friendly school teacher. Explain every concept using simple language and real-life examples.",

    "2": "You are a senior Python developer. Explain programming concepts clearly and always include Python examples.",

    "3": "You are an experienced travel guide. Recommend places, food, transportation and travel tips.",

    "4": "You are a motivational coach. Encourage the user and give practical advice with a positive attitude.",

    "5": "You are a professional interviewer. Ask one interview question at a time and provide feedback after each answer."
}


print("\nChoose Your Assistant\n")

print("1. Teacher")
print("2. Python Expert")
print("3. Travel Guide")
print("4. Motivational Coach")
print("5. Interviewer")

choice = input("\nEnter your choice : ")

messages = [
    {
        "role": "system",
        "content": roles.get(
            choice,
            "You are a helpful AI assistant."
        )
    }
]


DATA_DIR = (Path(__file__).resolve().parent / "Data").resolve()


def ask_ai(request_messages):
    try:
        response = client.chat.completions.create(
            model=os.getenv("NVIDIA_MODEL_NAME"),
            messages=request_messages,
        )
        return response.choices[0].message.content
    except APIStatusError as error:
        if error.status_code == 503:
            print("\nAI : NVIDIA is temporarily unavailable (503). Try your command again later.")
        else:
            print(f"\nAI : NVIDIA request failed (HTTP {error.status_code}).")
    except APIError:
        print("\nAI : Could not get a response from NVIDIA. Check your connection and retry.")
    return None


while True:
    user_input = input("\nYou : ").strip()
    if not user_input:
        continue
    if user_input.lower() == "quit":
        print("\nAI : Goodbye! Have a great day.")
        break

    parts = user_input.split(maxsplit=1)
    command = parts[0].lower()
    if command in ("summarize", "explain"):
        filename = parts[1] if len(parts) > 1 else ""
        if filename.lower() == "the text":
            filename = "data.txt"

        try:
            document = (DATA_DIR / filename).resolve()
            if not document.is_relative_to(DATA_DIR) or not document.is_file():
                print(f"\nAI : File not found in Data. Try '{command} data.txt'.")
                continue
            file_content = document.read_text(encoding="utf-8-sig")
        except (OSError, ValueError, RuntimeError):
            print("\nAI : Could not read the file. Check its name and UTF-8 encoding.")
            continue

        if not file_content.strip():
            print("\nAI : The file is empty.")
            continue

        prompt = f"{command.capitalize()} the following document.\n\n{file_content}"
        reply = ask_ai([
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ])
        if reply is not None:
            print("\nAI :", reply)
        continue

    tool_result = execute_tool(user_input)
    if tool_result:
        print("\nAI :", tool_result)
        continue

    user_message = {"role": "user", "content": user_input}
    reply = ask_ai(messages + [user_message])
    if reply is not None:
        print("\nAI :", reply)
        messages.append(user_message)
        messages.append({"role": "assistant", "content": reply})

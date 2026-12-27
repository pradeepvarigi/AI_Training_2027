"""Send one test prompt using the assistant's NVIDIA settings."""

import os
from time import monotonic

from dotenv import load_dotenv
from openai import APIConnectionError, APIError, APIStatusError, APITimeoutError, OpenAI, Timeout


def main():
    load_dotenv()
    settings = ("NVIDIA_BASE_URL", "NVIDIA_API_KEY", "NVIDIA_MODEL_NAME")
    missing = [name for name in settings if not os.getenv(name, "").strip()]
    if missing:
        print("Missing settings:", ", ".join(missing))
        return 1

    model = os.environ["NVIDIA_MODEL_NAME"]
    client = OpenAI(
        base_url=os.environ["NVIDIA_BASE_URL"],
        api_key=os.environ["NVIDIA_API_KEY"],
        timeout=Timeout(120, connect=10),
        max_retries=0,
    )
    print("Testing NVIDIA model:", model, flush=True)
    start = monotonic()
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "Reply with just OK."}],
            max_tokens=128,
        )
    except APITimeoutError as error:
        print(f"Timeout after {monotonic() - start:.1f}s.")
        phase = type(error.__cause__).__name__
        if phase == "ReadTimeout":
            print("Timed out waiting for data from NVIDIA. Try again later.")
        elif phase == "ConnectTimeout":
            print("Connection timed out. Check your network and NVIDIA_BASE_URL.")
        else:
            print("No reply confirmed.")
    except APIConnectionError:
        print("Could not connect. Check your network and NVIDIA_BASE_URL.")
    except APIStatusError as error:
        hints = {
            401: "Check NVIDIA_API_KEY.",
            403: "Check your access to this model.",
            404: "Check NVIDIA_BASE_URL and NVIDIA_MODEL_NAME.",
            429: "Check your rate limit or quota.",
            503: "Service temporarily unavailable. Try again later.",
        }
        print(f"HTTP {error.status_code}:", hints.get(error.status_code, "Request failed."))
        if "content safety screening" in str(error).lower():
            print("NVIDIA reported a content safety screening issue.")
    except APIError:
        print("The API request failed. No model reply confirmed.")
    else:
        reply = response.choices[0].message.content if response.choices else None
        if reply and reply.strip():
            print(f"Success in {monotonic() - start:.1f}s. Model replied:", reply.strip())
            return 0
        print("NVIDIA responded but returned no text.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

# ai_client.py - sends the prompt to Gemini and returns the answer as a Python dictionary.
import json
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()  # reads GEMINI_API_KEY from .env (on Render it comes from the Environment settings)

# Fast active models on Gemini API free tier:
# gemini-3.6-flash and gemini-3.5-flash-lite respond quickly within Render's timeout.
MAIN_MODEL = "gemini-3.6-flash"
BACKUP_MODEL = "gemini-3.5-flash-lite"

# How long we wait for ONE answer before giving up on that model (in milliseconds)
TIMEOUT_MS = 35000

# Models that use thinking_config instead of temperature
NEW_STYLE_MODELS = ["gemini-3.8-flash"]

# If the error contains one of these words, the AI is just busy: wait a little, then try the next one.
BUSY_WORDS = ["503", "UNAVAILABLE", "429", "RESOURCE_EXHAUSTED", "overloaded", "high demand"]

# If the error contains one of these words, this model cannot be used or was too slow:
# go straight to the next one.
SKIP_WORDS = [
    "404", "NOT_FOUND", "403", "PERMISSION_DENIED", "no longer available",
    "504", "DEADLINE_EXCEEDED", "Deadline expired",
    "timed out", "timeout", "Timeout",
]


def make_config(model):
    if model in NEW_STYLE_MODELS:
        return types.GenerateContentConfig(
            response_mime_type="application/json",
            thinking_config=types.ThinkingConfig(thinking_level="minimal"),
        )
    return types.GenerateContentConfig(response_mime_type="application/json", temperature=0)


def contains_any(text, words):
    for word in words:
        if word in text:
            return True
    return False


def ask_ai(prompt):
    # attempts=1 turns off the library's own hidden retries, so this file is in control
    client = genai.Client(
        http_options=types.HttpOptions(
            timeout=TIMEOUT_MS,
            retry_options=types.HttpRetryOptions(attempts=1),
        )
    )
    last_error = ""

    # Order of tries: main, backup, main again
    tries = [MAIN_MODEL, BACKUP_MODEL, MAIN_MODEL]

    for model in tries:
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config=make_config(model),
            )
            answer = json.loads(response.text)
            print("Answered by", model)  # shows in the logs
            return answer
        except json.JSONDecodeError:
            last_error = "The AI did not return valid JSON"
        except Exception as error:
            last_error = str(error)
            if contains_any(last_error, BUSY_WORDS):
                time.sleep(2)  # busy: wait a little, then try the next one
            elif contains_any(last_error, SKIP_WORDS):
                pass  # unusable or too slow: try the next one right away
            else:
                break  # for example a wrong key: trying again will not help

    raise RuntimeError(last_error)
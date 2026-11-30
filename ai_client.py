# ai_client.py - sends the prompt to Gemini and returns the answer as a Python dictionary.
import json
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()  # reads GEMINI_API_KEY from .env (on Render it comes from the Environment settings)

# The main model, and a backup model that is used if the main one is busy, slow, or missing.
# Model names change over time. If both stop working, check the model list in Google AI Studio.
MAIN_MODEL = "gemini-3.8-flash"
BACKUP_MODEL = "gemini-3.5-flash"

# How long we wait for ONE answer before giving up on that model (in milliseconds)
TIMEOUT_MS = 30000

# Models that should NOT be sent a temperature setting (and use quick "low" thinking instead)
NEW_STYLE_MODELS = ["gemini-3.8-flash"]

# If the error contains one of these words, the AI is just busy: wait a little, then try the next one.
BUSY_WORDS = ["503", "UNAVAILABLE", "429", "RESOURCE_EXHAUSTED", "overloaded", "high demand"]

# If the error contains one of these words, this model cannot be used or was too slow:
# go straight to the next one.
SKIP_WORDS = ["404", "NOT_FOUND", "403", "PERMISSION_DENIED", "no longer available",
              "timed out", "timeout", "Timeout"]


def make_config(model):
    if model in NEW_STYLE_MODELS:
        return types.GenerateContentConfig(
            response_mime_type="application/json",
            thinking_config=types.ThinkingConfig(thinking_level="low"),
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
# ai_client.py - sends the prompt to Gemini and returns the answer as a Python dictionary.
import json
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()  # reads GEMINI_API_KEY from .env (on Render it comes from the Environment settings)

# The main model, and a backup model that is used if the main one is busy.
# If you get a "model not found" error, change the names here.
MAIN_MODEL = "gemini-3.5-flash"
BACKUP_MODEL = "gemini-2.5-flash"

# If the error contains one of these words, the AI is just busy, so trying again can help.
BUSY_WORDS = ["503", "UNAVAILABLE", "429", "RESOURCE_EXHAUSTED", "overloaded", "high demand"]


def ask_ai(prompt):
    client = genai.Client()
    last_error = ""

    # Order of tries: main model, main model again, then the backup model
    tries = [MAIN_MODEL, MAIN_MODEL, BACKUP_MODEL]

    for model in tries:
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0,
                ),
            )
            return json.loads(response.text)
        except json.JSONDecodeError:
            last_error = "The AI did not return valid JSON"
        except Exception as error:
            last_error = str(error)
            busy = False
            for word in BUSY_WORDS:
                if word in last_error:
                    busy = True
            if not busy:
                break  # for example a wrong key: trying again will not help
            time.sleep(2)  # wait a little, then try again

    raise RuntimeError(last_error)
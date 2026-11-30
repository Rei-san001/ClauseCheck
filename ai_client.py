# ai_client.py - sends the prompt to Gemini and returns the answer as a Python dictionary.
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()  # reads GEMINI_API_KEY from .env

# If you get a "model not found" error, change this to "gemini-2.5-flash"
MODEL = "gemini-3.5-flash"


def ask_ai(prompt):
    client = genai.Client()
    last_error = ""
    for attempt in range(2):  # try twice if the answer is not valid JSON
        try:
            response = client.models.generate_content(
                model=MODEL,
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
            break  # no point retrying other errors (wrong key, rate limit)
    raise RuntimeError(last_error)
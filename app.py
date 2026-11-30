# app.py - the Flask server. It shows the web page and handles the /check request.
from flask import Flask, send_from_directory, request, jsonify
from dotenv import load_dotenv

from splitter import split_into_sentences, split_with_locations, number_text
from prompts import build_prompt
from ai_client import ask_ai
from validator import clean_findings

load_dotenv()  # reads your secret key from the .env file

app = Flask(__name__, static_folder="static")

DOC_TYPES = ["rental", "job", "website"]
MAX_CHARS = 40000      # longest text we accept
MAX_SENTENCES = 300    # most sentences we send to the AI


@app.route("/")
def home():
    # Shows the web page
    return send_from_directory("static", "index.html")


@app.route("/health")
def health():
    # A quick test route: open /health in the browser to see if the server is alive
    return {"status": "ok"}


@app.route("/check", methods=["POST"])
def check():
    # 1. Read what the page sent
    data = request.get_json(silent=True) or {}
    doc_type = str(data.get("doc_type", "")).strip()
    text = str(data.get("text", "")).strip()

    # 2. Check the input
    if doc_type not in DOC_TYPES:
        return jsonify({"error": "Please choose a document type."}), 400
    if text == "":
        return jsonify({"error": "Please paste some text first."}), 400
    if len(text) > MAX_CHARS:
        return jsonify({"error": "That text is too long. Please paste a smaller part (up to about 6,000 words)."}), 400

    # 3. Split into numbered sentences
    locations = split_with_locations(text)
    sentences = [item["text"] for item in locations]
    if len(sentences) == 0:
        return jsonify({"error": "We could not find any sentences in that text."}), 400
    if len(sentences) > MAX_SENTENCES:
        return jsonify({"error": "That text has too many sentences. Please paste a smaller part."}), 400

    # 4. Build the instructions and ask the AI
    prompt = build_prompt(doc_type, number_text(sentences))
    try:
        answer = ask_ai(prompt)
    except Exception as error:
        print("AI error:", error)  # shows in your terminal so you can debug
        return jsonify({"error": "The AI service could not answer right now. Please try again in a minute."}), 502

    # 5. Run the sentence check
    result, removed, notes = clean_findings(answer, len(sentences), doc_type)

    # 6. Send everything back to the page
    return jsonify({
        "sentences": sentences,
        "locations": locations,
        "top_points": result["top_points"],
        "findings": result["findings"],
        "removed": removed,
        "notes": notes,
    })


if __name__ == "__main__":
    app.run(debug=True)
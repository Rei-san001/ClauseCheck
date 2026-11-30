# splitter.py - splits the pasted text into numbered sentences.
import re


SMALL_WORDS = ["a", "an", "and", "the", "of", "to", "for", "in", "on", "or", "at", "by", "with", "from", "as"]


def looks_like_heading(piece):
    # A heading is short, has no full stop at the end, and (apart from small
    # words like "and" or "the") every word starts with a capital letter.
    words = piece.split()
    if len(words) >= 8:
        return False
    last = piece.rstrip("\"')\u201d\u2019")
    if last.endswith((".", "!", "?", ":", ";")):
        return False
    for word in words:
        if word.lower() in SMALL_WORDS:
            continue
        if not (word[0].isupper() or word[0].isdigit()):
            return False
    return True


def is_heading_line(line):
    # Strip a leading number like "2." or "(a)" before checking if it's a heading
    cleaned = re.sub(r'^(\d+\.|\([a-zA-Z0-9]+\))\s+', '', line)
    if cleaned.isupper() and len(cleaned.split()) < 8:
        return True
    if looks_like_heading(cleaned):
        return True
    return False


def is_new_section_line(line):
    # True if a line starts a new numbered/lettered section or is a heading
    if re.match(r'^(\d+\.|\([a-zA-Z0-9]+\))\s+', line):
        return True
    return is_heading_line(line)

def split_with_locations(text):
    # Returns [{"text": "...", "line": 4, "section": "2. Working Hours"}, ...]
    paragraphs = []
    current_section = ""

    for line_idx, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if line == "":
            continue

        if is_heading_line(line):
            current_section = line

        if (
            len(paragraphs) > 0
            and not paragraphs[-1]["text"].rstrip("\"')\u201d\u2019").endswith((".", "!", "?", ":"))
            and not is_heading_line(paragraphs[-1]["text"])
            and not is_new_section_line(line)
        ):
            paragraphs[-1]["text"] += " " + line
        else:
            paragraphs.append({
                "text": line,
                "line": line_idx,
                "section": current_section,
            })

    results = []
    for para in paragraphs:
        pieces = re.split(r'(?<=[.!?])\s+(?=[A-Z"(])', para["text"])
        for piece in pieces:
            piece = piece.strip()
            if len(piece.split()) < 3:
                continue
            if piece.isupper() and len(piece.split()) < 8:
                continue
            if looks_like_heading(piece):
                continue
            results.append({
                "text": piece,
                "line": para["line"],
                "section": para["section"],
            })
    return results

def split_into_sentences(text):
    # Step 1: join wrapped lines inside a paragraph (for example from PDFs)
    # when the previous line did not end a sentence, is not a heading,
    # and the new line is not a new section or heading.
    paragraphs = []
    for line in text.splitlines():
        line = line.strip()
        if line == "":
            continue
        if (
            len(paragraphs) > 0
            and not paragraphs[-1].rstrip("\"')\u201d\u2019").endswith((".", "!", "?", ":"))
            and not is_heading_line(paragraphs[-1])
            and not is_new_section_line(line)
        ):
            paragraphs[-1] = paragraphs[-1] + " " + line
        else:
            paragraphs.append(line)

    # Step 2: split each paragraph into sentences
    sentences = []
    for paragraph in paragraphs:
        pieces = re.split(r'(?<=[.!?])\s+(?=[A-Z"(])', paragraph)
        for piece in pieces:
            piece = piece.strip()
            # skip tiny pieces like "1." or short headings
            if len(piece.split()) < 3:
                continue
            # skip short ALL-CAPS headings like "RESIDENTIAL LEASE AGREEMENT"
            # (long ALL-CAPS sentences are kept, because they are often important)
            if piece.isupper() and len(piece.split()) < 8:
                continue
            # skip Title Case headings like "Repairs and Maintenance"
            if looks_like_heading(piece):
                continue
            sentences.append(piece)
    return sentences


def number_text(sentences):
    # Turns the list into: [1] first sentence \n [2] second sentence ...
    result = ""
    for i in range(len(sentences)):
        result = result + "[" + str(i + 1) + "] " + sentences[i] + "\n"
    return result
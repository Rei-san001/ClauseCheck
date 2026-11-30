# validator.py - the sentence check.
# Takes the AI's answer and removes or fixes anything that does not make sense.
from checklists import CATEGORIES

VALID_COLORS = ["red", "yellow"]

# If the AI says one of these, we add a warning to the reason.
LEGAL_PHRASES = [
    "illegal",
    "against the law",
    "required by law",
    "legally required",
    "legally responsible",
    "violates the law",
    "unlawful",
]


def clean_findings(data, sentence_count, doc_type):
    # Returns: (clean_data, removed_count, notes)
    # removed_count only counts AI points that were INVALID (bad sentence number,
    # bad color, missing reason, ...). Green findings we leave out on purpose
    # are NOT counted, so the number stays honest for your write-up.
    removed = 0
    left_out_green = 0
    notes = []
    clean = []
    used_ids = []
    allowed = CATEGORIES[doc_type]

    findings = []
    if isinstance(data, dict) and isinstance(data.get("findings"), list):
        findings = data["findings"]

    for f in findings:
        # must be a dictionary
        if not isinstance(f, dict):
            removed += 1
            notes.append("Removed a finding that was not in the right format")
            continue

        # sentence number must exist
        try:
            sid = int(f.get("sentence_id"))
        except (TypeError, ValueError):
            removed += 1
            notes.append("Removed a finding with no valid sentence number")
            continue
        if sid < 1 or sid > sentence_count:
            removed += 1
            notes.append("Removed finding for sentence " + str(sid) + ": that sentence does not exist")
            continue

        # only one finding per sentence
        if sid in used_ids:
            removed += 1
            notes.append("Removed a second finding for sentence " + str(sid))
            continue

        # we only show red and yellow; green is left out on purpose
        color = str(f.get("color", "")).lower().strip()
        if color == "green":
            left_out_green += 1
            continue
        if color not in VALID_COLORS:
            removed += 1
            notes.append("Removed finding for sentence " + str(sid) + ": bad color")
            continue

        # reason must not be empty
        reason = str(f.get("reason", "")).strip()
        if reason == "":
            removed += 1
            notes.append("Removed finding for sentence " + str(sid) + ": no reason")
            continue

        # red and yellow need a suggestion
        suggestion = str(f.get("ask_for_instead", "")).strip()
        if suggestion == "":
            removed += 1
            notes.append("Removed finding for sentence " + str(sid) + ": no suggestion")
            continue

        unsure = bool(f.get("unsure", False))

        # category must be one of the allowed names (otherwise mark unsure)
        category = str(f.get("category", "")).lower().strip()
        if category not in allowed:
            unsure = True
            notes.append("Sentence " + str(sid) + ": category '" + category + "' is not on the checklist, marked unsure")

        # safety net: the AI should not say what the law requires
        lower_reason = reason.lower()
        for phrase in LEGAL_PHRASES:
            if phrase in lower_reason:
                unsure = True
                reason = reason + " (Rules about this depend on where you live.)"
                notes.append("Sentence " + str(sid) + ": legal wording found, warning added")
                break

        used_ids.append(sid)
        clean.append({
            "sentence_id": sid,
            "color": color,
            "category": category,
            "reason": reason,
            "ask_for_instead": suggestion,
            "unsure": unsure,
        })

    if left_out_green > 0:
        notes.append("Left out " + str(left_out_green) + " finding(s) that looked fine")

    # sort by sentence number
    clean.sort(key=lambda item: item["sentence_id"])

    # top points: up to 5 non-empty strings
    top_points = []
    if isinstance(data, dict) and isinstance(data.get("top_points"), list):
        for p in data["top_points"]:
            if isinstance(p, str) and p.strip() != "" and len(top_points) < 5:
                top_points.append(p.strip())

    result = {"top_points": top_points, "findings": clean}
    return result, removed, notes
# test_pipeline.py - runs the whole chain: split -> prompt -> AI -> validate.
# Run:  python test_pipeline.py
# Or with your own file:  python test_pipeline.py samples/rental_1.txt

import sys
from splitter import split_into_sentences, number_text
from prompts import build_prompt
from ai_client import ask_ai
from validator import clean_findings

DOC_TYPE = "rental"   # change to "job" or "website" for other tests

SAMPLE_TEXT = """RESIDENTIAL LEASE AGREEMENT

1. Rent
The tenant shall pay rent of $500 on the first day of each month. A late fee of $50 per day will be
charged for any rent paid after the 5th.

2. Deposit
If the tenant leaves without giving 60 days written notice, the entire security deposit is forfeited.

3. Access
The landlord may enter the property at any time without notice.

4. Repairs
The tenant is responsible for all repairs, including structural repairs.

5. Renewal
This lease renews automatically for another 12 months unless cancelled 90 days before it ends.
"""

if len(sys.argv) > 1:
    with open(sys.argv[1], encoding="utf-8") as file:
        text = file.read()
else:
    text = SAMPLE_TEXT

sentences = split_into_sentences(text)
print("Sentences found: " + str(len(sentences)))
for i in range(len(sentences)):
    print("  [" + str(i + 1) + "] " + sentences[i])
print()

prompt = build_prompt(DOC_TYPE, number_text(sentences))

try:
    answer = ask_ai(prompt)
except Exception as error:
    print("Something went wrong:")
    print(error)
    sys.exit()

result, removed, notes = clean_findings(answer, len(sentences), DOC_TYPE)

print("TOP POINTS")
for p in result["top_points"]:
    print("  - " + p)
print()
print("FINDINGS (after the sentence check)")
for f in result["findings"]:
    flag = " (UNSURE)" if f["unsure"] else ""
    print("  Sentence " + str(f["sentence_id"]) + " [" + f["color"].upper() + "] " + f["category"] + flag)
    print("    Why: " + f["reason"])
    if f["ask_for_instead"] != "":
        print("    Ask for: " + f["ask_for_instead"])
print()
print("Removed by the check: " + str(removed))
for n in notes:
    print("  note: " + n)
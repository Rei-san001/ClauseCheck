# ClauseCheck — Plain-Language Contract Checker

**Understand the fine print before you sign.**

ClauseCheck is an AI-powered web application that helps students, renters, job seekers, and everyday users understand complex agreements. It analyzes contract text, identifies potentially risky or unclear clauses, explains them in plain language, and suggests questions users can ask before signing.

**Disclaimer:** ClauseCheck is an educational and informational tool, not a substitute for professional legal advice. AI-generated interpretations may be incomplete or inaccurate, and legal requirements vary by jurisdiction.


## 1. Problem Statement

Rental agreements, employment contracts, and website terms often contain complicated legal language that can be difficult to understand without legal knowledge.

Students and first-time renters or job seekers may overlook important conditions, including:

- Unfavorable security deposit and refund terms
- Excessive penalties or unclear termination conditions
- Unpaid overtime and restrictive employment clauses
- Automatic subscription renewals
- Broad data-sharing or intellectual property provisions

Professional legal consultations may be inaccessible or costly, while general-purpose AI chatbots do not always provide structured, document-specific explanations.

**ClauseCheck aims to make contract language easier to understand and help users identify terms worth questioning before agreeing to them.**

## 2. Our Solution

ClauseCheck provides a simple interface where users can paste agreement text and receive an AI-assisted review.

The application identifies potentially concerning clauses, explains their possible implications in accessible language, and suggests constructive questions users can raise with the other party.

Instead of presenting unverified legal conclusions, ClauseCheck focuses on helping users understand what a clause says and why it may deserve attention.

## 3. Key Features

- **AI-Powered Clause Analysis:** Uses Google Gemini to identify potentially risky or unclear clauses in rental agreements, job contracts, and website terms.

- **Color-Coded Risk Indicators:** Highlights high-risk clauses in red and clauses worth reviewing in yellow.

- **Plain-Language Explanations:** Explains complicated agreement terms in simple, understandable language.

- **Suggested Questions:** Provides polite, actionable questions users can ask before signing an agreement.

- **Clause Location Tracking:** Identifies the line number and section associated with flagged clauses.

- **Interactive Document Highlighting:** Highlights flagged sentences and lets users navigate directly to them.

- **Built-in Sample Agreements:** Allows users to test ClauseCheck without providing their own documents.

- **AI Response Validation:** Filters invalid sentence references, unsupported categories, and incorrectly formatted findings before displaying results.


## 4. Live Demo

**Live Application:** https://clausecheck-okff.onrender.com/

Try the application directly in your browser without installing anything (hosted on Render's free tier — if the page takes ~30 seconds on the first load, it is waking up from sleep).

### How to Use

1. Open the ClauseCheck web application.
2. Select a document type: **Rental**, **Job/Internship**, or **Website/App Terms**.
3. Paste the agreement text into the input field, or click **Try an example** to load sample text instantly.
4. Click **Check Contract**.
5. Review the Key Takeaways and Flagged Clauses (with exact line numbers, plain-English explanations, and **"What to ask for instead"** questions).
6. Click **Locate in text ↓** on any card to jump directly to that highlighted sentence in the **Highlighted Document** preview below.

**Privacy & Disclaimer: Avoid submitting sensitive personal information such as identification numbers, financial details, or residential addresses. ClauseCheck provides plain-language guidance to help you ask better questions and is not formal legal advice.**

## 5. Technologies Used

- Backend: Python, Flask, Gunicorn

- AI / LLM: Google Gemini API (google-genai SDK — gemini-3.6-flash with gemini-3.5-flash-lite automatic fallback and structured JSON output)

- Frontend: HTML5, CSS3, Vanilla JavaScript (Fetch API, smooth scroll & inline DOM highlighting)

- Deployment & Tooling: Render, Git & GitHub, pytest, python-dotenv

## 6. Target Users

Students & Interns reviewing internship agreements, stipend terms, and first job offers.

Tenants & Renters checking apartment leases for unfair deposit deductions, maintenance shifts, or unannounced landlord entry.

Freelancers & Job Seekers identifying personal-project IP claims, unpaid overtime, or overly broad non-compete clauses.

Everyday Consumers spotting hidden auto-renewals, data-selling licenses, and liability waivers in app and website Terms of Service.

## 7. System Architecture

![ClauseCheck System Architecture](SystemArchitecture.png)

## 8. Run it on your computer

1. Create a virtual environment: `python -m venv venv`
2. Turn it on: Windows `venv\Scripts\activate`, Mac/Linux `source venv/bin/activate`
3. Install: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your key
5. Start: `python app.py`
6. Open http://127.0.0.1:5000

The ClauseCheck application should now be running locally.

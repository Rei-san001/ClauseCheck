const button = document.getElementById("check_button");
const clearButton = document.getElementById("clear_button");
const exampleButton = document.getElementById("example_button");
const textInput = document.getElementById("text");
const statusLine = document.getElementById("status");
const resultsSection = document.getElementById("results");
const summaryBox = document.getElementById("summary_box");
const topPointsList = document.getElementById("top_points_list");
const findingsTitle = document.getElementById("findings_title");
const sentenceBadge = document.getElementById("sentence_badge");
const findingsList = document.getElementById("findings_list");
const notesPanel = document.getElementById("notes_panel");
const notesList = document.getElementById("notes_list");

// Short sample texts for the "Try an example" button
const EXAMPLES = {
  rental: `The tenant shall pay rent of $500 on the first day of each month. A late fee of $50 per day will be charged for any rent paid after the 5th. If the tenant leaves without giving 60 days written notice, the entire security deposit is forfeited. The landlord may enter the property at any time without notice. The tenant is responsible for all repairs, including structural repairs. This lease renews automatically for another 12 months unless cancelled 90 days before it ends.`,
  job: `The employee will work 50 hours per week, and any hours beyond 50 are not paid. The employee may not work for any competing business anywhere in the country for 3 years after leaving the company. All ideas and work created by the employee, including work done in their own time, belong to the company. The employee must repay the full cost of training if they leave within 2 years. Either party may end this contract by giving 30 days written notice. The company will pay a salary of $2,000 per month on the last working day of each month.`,
  website: `We may share your personal information with our advertising partners. Your subscription renews automatically each year, and you can cancel only by sending a letter by post. We may change these terms at any time without telling you. Any dispute must be resolved through private arbitration, and you give up your right to join a class action. You keep ownership of what you upload, but you give us a permanent license to use it for any purpose. Refunds are not available under any circumstances. You can request deletion of your account by contacting support.`,
};

exampleButton.addEventListener("click", function () {
  const docType = document.getElementById("doc_type").value;
  textInput.value = EXAMPLES[docType] || "";
  statusLine.textContent = "";
  statusLine.className = "status-text";
});

clearButton.addEventListener("click", function () {
  textInput.value = "";
  statusLine.textContent = "";
  statusLine.className = "status-text";
  resultsSection.classList.add("hidden");
});

button.addEventListener("click", async function () {
  const docType = document.getElementById("doc_type").value;
  const text = textInput.value.trim();

  if (!text) {
    statusLine.textContent = "Please paste some contract text first.";
    statusLine.className = "status-text status-error";
    return;
  }

  statusLine.textContent = "Analyzing clauses...";
  statusLine.className = "status-text";
  resultsSection.classList.add("hidden");
  button.disabled = true;

  try {
    const response = await fetch("/check", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ doc_type: docType, text: text }),
    });

    // If the server crashed, the reply may not be JSON
    let data = {};
    try {
      data = await response.json();
    } catch (parseError) {
      data = {};
    }

    if (!response.ok) {
      statusLine.textContent =
        data.error ||
        "The server had a problem. Check the terminal where python app.py is running.";
      statusLine.className = "status-text status-error";
    } else {
      statusLine.textContent = "";
      renderResults(data);
    }
  } catch (error) {
    statusLine.textContent =
      "Could not reach the server. Make sure python app.py is running.";
    statusLine.className = "status-text status-error";
  }

  button.disabled = false;
});

function renderResults(data) {
  const sentences = Array.isArray(data.sentences) ? data.sentences : [];
  const findings = Array.isArray(data.findings) ? data.findings : [];
  const topPoints = Array.isArray(data.top_points) ? data.top_points : [];
  const notes = Array.isArray(data.notes) ? data.notes : [];

  sentenceBadge.textContent =
    sentences.length +
    (sentences.length === 1 ? " sentence checked" : " sentences checked");

  // 1. Key Takeaways
  topPointsList.innerHTML = "";
  if (topPoints.length > 0) {
    topPoints.forEach((point) => {
      const li = document.createElement("li");
      li.textContent = point;
      topPointsList.appendChild(li);
    });
    summaryBox.classList.remove("hidden");
  } else {
    summaryBox.classList.add("hidden");
  }

  // 2. Risk Cards
  findingsList.innerHTML = "";
  if (findings.length === 0) {
    findingsTitle.textContent = "Flagged Clauses (0)";
    const cleanDiv = document.createElement("div");
    cleanDiv.className = "clean-state";
    cleanDiv.textContent =
      "No major red or yellow flags stood out in these clauses. Still read every line carefully before signing.";
    findingsList.appendChild(cleanDiv);
  } else {
    findingsTitle.textContent = "Flagged Clauses (" + findings.length + ")";

    findings.forEach((item) => {
      const card = document.createElement("article");
      const colorClass = item.color === "red" ? "red" : "yellow";
      card.className = "risk-card " + colorClass;

      // Badges row
      const badges = document.createElement("div");
      badges.className = "card-badges";

      const riskBadge = document.createElement("span");
      riskBadge.className = "badge badge-" + colorClass;
      riskBadge.textContent =
        colorClass === "red" ? "High Risk" : "Worth Checking";
      badges.appendChild(riskBadge);

      if (item.category) {
        const catBadge = document.createElement("span");
        catBadge.className = "badge badge-category";
        catBadge.textContent = item.category;
        badges.appendChild(catBadge);
      }

      if (item.unsure) {
        const unsureBadge = document.createElement("span");
        unsureBadge.className = "badge badge-unsure";
        unsureBadge.textContent = "⚠️ Worth a second look";
        badges.appendChild(unsureBadge);
      }

      card.appendChild(badges);

      // Original sentence quote
      const originalText = sentences[item.sentence_id - 1];
      if (originalText) {
        const quote = document.createElement("p");
        quote.className = "sentence-quote";

        const numSpan = document.createElement("span");
        numSpan.className = "sentence-num";
        numSpan.textContent = "[" + item.sentence_id + "]";

        quote.appendChild(numSpan);
        quote.appendChild(document.createTextNode(" “" + originalText + "”"));
        card.appendChild(quote);
      }

      // Plain-English explanation
      const reasonP = document.createElement("p");
      reasonP.className = "reason-text";
      reasonP.textContent = item.reason;
      card.appendChild(reasonP);

      // Ask for instead box
      if (item.ask_for_instead) {
        const askDiv = document.createElement("div");
        askDiv.className = "ask-box";

        const askLabel = document.createElement("strong");
        askLabel.textContent = "What to ask for instead: ";

        askDiv.appendChild(askLabel);
        askDiv.appendChild(document.createTextNode(item.ask_for_instead));
        card.appendChild(askDiv);
      }

      findingsList.appendChild(card);
    });
  }

  // 3. Validation notes (collapsible)
  notesList.innerHTML = "";
  if (notes.length > 0) {
    notes.forEach((note) => {
      const li = document.createElement("li");
      li.textContent = note;
      notesList.appendChild(li);
    });
    notesPanel.classList.remove("hidden");
  } else {
    notesPanel.classList.add("hidden");
  }

  resultsSection.classList.remove("hidden");
}

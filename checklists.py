# checklists.py - what the AI should look for in each type of document.
# Edit these lists freely. Each item is one thing to look for.

CHECKLISTS = {
    "rental": [
        "Security deposit: amount, when it is returned, reasons for deductions",
        "Penalty fees: late rent, early move-out, lost keys",
        "Notice period to leave, and what happens if notice is late",
        "Who pays for repairs and maintenance",
        "Rent increases: how much and how often",
        "Landlord's right to enter the home",
        "Rules on guests, subletting, and roommates",
        "Automatic renewal",
        "Utilities and who pays them",
    ],
    "job": [
        "Pay: amount, when paid, unpaid trial or unpaid overtime",
        "Working hours and overtime",
        "Notice period and termination terms",
        "Non-compete clause (limits on working elsewhere afterward)",
        "Ownership of your work or ideas",
        "Confidentiality rules that are too broad",
        "Repayment of training costs if you leave",
        "Probation period terms",
        "Leave and benefits",
    ],
    "website": [
        "Selling or sharing your data",
        "Tracking and advertising",
        "Automatic renewal and hard-to-cancel subscriptions",
        "Account deletion and data deletion",
        "Changing the terms without telling you",
        "Giving up the right to sue (forced arbitration)",
        "Who owns what you upload",
        "Refund rules",
    ],
}


# Short fixed names for each checklist item (same order as CHECKLISTS above).
# The AI must use these exact names. The validator checks them.
CATEGORIES = {
    "rental": [
        "deposit",
        "penalty fees",
        "notice period",
        "repairs",
        "rent increase",
        "landlord entry",
        "guests and subletting",
        "auto-renewal",
        "utilities",
    ],
    "job": [
        "pay",
        "hours and overtime",
        "notice and termination",
        "non-compete",
        "ownership of work",
        "confidentiality",
        "training cost repayment",
        "probation",
        "leave and benefits",
    ],
    "website": [
        "data selling or sharing",
        "tracking and ads",
        "auto-renewal and cancellation",
        "account and data deletion",
        "changing terms",
        "forced arbitration",
        "ownership of uploads",
        "refunds",
    ],
}
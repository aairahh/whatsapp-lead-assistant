"""WhatsApp lead assistant demo: read a message, score the lead, prepare a reply.

The steps match workflow.json. Simple rules stand in for the language model,
and no real message is sent.
"""
import re

# Made-up WhatsApp events: id, type, phone, text
EVENTS = [
    ("m1", "message", "910000000001", "Looking for a 2 BHK, budget 80 lakh. Can I visit this weekend?"),
    ("m2", "message", "910000000002", "Is a 3 BHK available? Budget is 1.2 crore"),
    ("m3", "message", "910000000003", "Hello"),
    ("m1", "message", "910000000001", "Looking for a 2 BHK, budget 80 lakh. Can I visit this weekend?"),
    ("s1", "status", "910000000002", ""),
    ("m4", "message", "910000000004", "STOP"),
]

REPLIES = {
    "HOT": "Thank you. Which day suits you for a visit?",
    "WARM": "Thank you. Would you like to book a site visit?",
    "COLD": "Hello. What size of home and budget do you have in mind?",
    "OPTED_OUT": None,
}


def new_messages(events):
    """Drop delivery notices, and keep each message id once."""
    seen = set()
    for event_id, kind, phone, text in events:
        if kind == "message" and event_id not in seen:
            seen.add(event_id)
            yield phone, text


def read_details(text):
    """Find the home size, the budget in lakh and a visit request."""
    text = text.lower()
    home = re.search(r"(\d)\s*bhk", text)
    money = re.search(r"([\d.]+)\s*(lakh|crore)", text)
    budget = None
    if money:
        budget = float(money[1]) * (100 if money[2] == "crore" else 1)
    return {
        "opted_out": text.strip() == "stop",
        "home": f"{home[1]} BHK" if home else None,
        "budget_lakh": budget,
        "wants_visit": bool(re.search(r"visit|see the", text)),
    }


def score_lead(details):
    """Start at 20 and add 20 for each useful detail. Keep the reasons."""
    reasons = []
    if details["home"]:
        reasons.append("home size given")
    if details["budget_lakh"]:
        reasons.append("budget given")
    if details["wants_visit"]:
        reasons.append("wants a visit")
    score = 20 + 20 * len(reasons)
    if details["opted_out"]:
        level = "OPTED_OUT"
    elif score >= 80:
        level = "HOT"
    elif score >= 60:
        level = "WARM"
    else:
        level = "COLD"
    return score, level, reasons


def run(events):
    """Return one saved row for each person who wrote in."""
    rows = []
    for phone, text in new_messages(events):
        score, level, reasons = score_lead(read_details(text))
        reply = REPLIES[level]
        rows.append({
            "phone": phone,
            "level": level,
            "score": score,
            "reasons": ", ".join(reasons),
            "reply": reply,
            "alert_owner": level == "HOT",
            "delivery": "simulated" if reply else "not_sent",
        })
    return rows


if __name__ == "__main__":
    for row in run(EVENTS):
        print(f"{row['level']:<11}{row['score']:<5}{row['delivery']:<11}{row['reply'] or 'no reply'}")

from state.conversation import State
from warranty.checker import check_warranty
from db.models import create_claim
from llm.ai_helper import ai_extract_serial_and_issue, summarize_issue
import re

SERIAL_REGEX = r"[A-Z]{3}[0-9]{5}"

def extract_serial_regex(text):
    match = re.search(SERIAL_REGEX, text.upper())
    return match.group(0) if match else None


def handle_state(session, user_input: str):
    user_input = (user_input or "").strip()
    state = session.get("state", State.START)

    # ───────── INIT ─────────
    if user_input == "__INIT__":
        session.clear()
        session["state"] = State.ASK_SERIAL
        return (
            "Hello! 👋\n"
            "I’m your AI-powered Warranty Claim Assistant.\n"
            "You can explain your problem or include the device serial number."
        )

    # ───────── ASK SERIAL ─────────
    if state == State.ASK_SERIAL:
        if not user_input:
            return None

        # 1️⃣ Regex extraction (fast)
        serial = extract_serial_regex(user_input)
        issue_text = None

        # 2️⃣ AI fallback if regex fails or issue included
        if not serial or len(user_input.split()) > 3:
            ai_data = ai_extract_serial_and_issue(user_input)
            serial = serial or ai_data.get("serial")
            issue_text = ai_data.get("issue")

        if not serial:
            return "❌ I couldn’t find a serial number. Please include it in your message."

        valid, result = check_warranty(serial)

        if not valid:
            return result

        session["device"] = dict(result)
        session["state"] = State.ASK_ISSUE

        if issue_text:
            session["pending_issue"] = issue_text
            return "✅ Warranty is valid. I detected an issue — please confirm or add more details."

        return "✅ Warranty is valid. Please describe the issue."

    # ───────── ASK ISSUE ─────────
    if state == State.ASK_ISSUE:
        if not user_input:
            return None

        device = session["device"]

        raw_issue = user_input.strip()

        # 🧠 Try AI summarization
        summary = summarize_issue(raw_issue)

        # 🛡️ SAFETY CHECK: reject fallback / garbage AI responses
        BAD_AI_PHRASES = [
            "high demand",
            "trouble connecting",
            "received your message",
            "will proceed",
            "currently experiencing"
        ]

        clean_issue = raw_issue  # default = user text

        if summary and summary != raw_issue:
            if not any(p in summary.lower() for p in BAD_AI_PHRASES):
                clean_issue = summary

        # ✅ Always store clean_issue (never AI apology)
        claim_id = create_claim(device["id"], clean_issue)

        session.clear()
        session["state"] = State.START

        return {
        "message": (
        "✅ Claim Submitted Successfully\n\n"
        f"• Device: {device['brand']} {device['model']}\n"
        f"• Serial: {device['serial_number']}\n"
        f"• Issue (recorded): {clean_issue}\n"
        f"• Status: Pending Review\n"
        f"• Claim ID: {claim_id}\n"
        ),
        "claim_id": claim_id   # ✅ IMPORTANT
}




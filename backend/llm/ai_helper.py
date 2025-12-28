import re
import json   # ✅ REQUIRED
from llm.llm_client import call_llm

SERIAL_REGEX = r"[A-Z0-9]{5,}"


def ai_extract_serial_and_issue(user_text: str):
    system_prompt = """
    Extract serial number and issue from the user text.
    Return JSON with keys: serial_number, issue
    """

    response = call_llm(system_prompt, user_text)

    try:
        data = json.loads(response)
        return {
            "serial_number": data.get("serial_number"),
            "issue": data.get("issue")
        }
    except Exception:
        return {
            "serial_number": None,
            "issue": user_text
        }


def summarize_issue(issue_text: str) -> str:
    system_prompt = (
        "You are a support assistant.\n"
        "Summarize the following issue in one short, clear up to 5 words sentence "
        "suitable for an admin dashboard."
    )

    return call_llm(system_prompt, issue_text)

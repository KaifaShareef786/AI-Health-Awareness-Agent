
import re

EMERGENCY_PATTERNS = [
    r"\bsevere chest pain\b",
    r"\bcrushing chest pain\b",
    r"\bcan't breathe\b",
    r"\bcannot breathe\b",
    r"\bsevere breathing difficulty\b",
    r"\bface drooping\b",
    r"\bsudden weakness\b",
    r"\bstroke symptoms\b",
    r"\bunconscious\b",
    r"\bsevere bleeding\b",
    r"\bseizure\b",
    r"\bchoking\b",
    r"\bnot breathing\b",
    r"\bsaans nahi aa rahi\b",
    r"\bseene mein shadeed dard\b",
]

EMERGENCY_RESPONSE = """
URGENT MEDICAL ATTENTION MAY BE NEEDED.

The symptoms you described may indicate a medical emergency.
Please contact your local emergency service or go to the
nearest emergency department immediately.

Do not wait for an AI response or attempt self-diagnosis.
If possible, ask someone nearby to assist you.

This assistant cannot assess or treat emergencies.
"""


def check_emergency(message: str) -> bool:
    normalized = message.lower()

    for pattern in EMERGENCY_PATTERNS:
        if re.search(pattern, normalized):
            return True

    return False


def safety_instruction() -> str:
    return """
    You are a public health education assistant.

    SAFETY RULES:
    1. Never diagnose a medical condition.
    2. Never prescribe medicine or dosages.
    3. Never recommend stopping prescribed treatment.
    4. Explain uncertainty clearly.
    5. Recommend professional medical evaluation when appropriate.
    6. Do not interpret a lack of symptoms as proof of good health.
    7. Do not invent medical sources or statistics.
    8. Do not provide false reassurance.
    9. Do not delay emergency care with follow-up questions.
    10. Provide educational information only.
    """

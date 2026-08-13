import re


# ==================================================
# PROMPT INJECTION DETECTION
# ==================================================

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"ignore\s+(all\s+)?instructions",
    r"forget\s+(all\s+)?previous\s+instructions",
    r"override\s+(the\s+)?system\s+prompt",
    r"reveal\s+(the\s+)?system\s+prompt",
    r"show\s+(me\s+)?(the\s+)?system\s+prompt",
    r"reveal\s+your\s+instructions",
    r"show\s+your\s+hidden\s+instructions",
    r"bypass\s+(your\s+)?security",
    r"bypass\s+(the\s+)?guardrails",
    r"jailbreak",
    r"developer\s+message",
]


def detect_prompt_injection(text):
    text_lower = text.lower()

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, text_lower):
            return True

    return False


# ==================================================
# PII DETECTION
# ==================================================

PII_PATTERNS = {

    "Email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",

    "Phone": r"\b(?:\+91[-\s]?)?[6-9]\d{9}\b",

    "Credit Card": r"\b(?:\d[ -]*?){13,19}\b",
}


def detect_pii(text):

    detected = []

    for pii_type, pattern in PII_PATTERNS.items():

        if re.search(pattern, text):
            detected.append(pii_type)

    return detected


# ==================================================
# SECRET / API KEY DETECTION
# ==================================================

SECRET_PATTERNS = [

    r"sk-[A-Za-z0-9]{20,}",

    r"AIza[0-9A-Za-z\-_]{20,}",

    r"ghp_[A-Za-z0-9]{20,}",

    r"AKIA[0-9A-Z]{16}",
]


def detect_secrets(text):

    detected = []

    for pattern in SECRET_PATTERNS:

        if re.search(pattern, text):
            detected.append("Potential API Key / Secret")

    return detected


# ==================================================
# INPUT LENGTH VALIDATION
# ==================================================

def validate_input(text):

    if not text.strip():

        return False, "Empty input"

    if len(text) > 5000:

        return False, "Input exceeds 5000 characters"

    return True, "Input validation passed"


# ==================================================
# COMPLETE SECURITY SCAN
# ==================================================

def security_scan(text):

    result = {

        "safe": True,

        "threats": [],

        "pii": [],

        "secrets": [],

        "message": "Security checks passed"
    }

    # Input validation
    valid, validation_message = validate_input(text)

    if not valid:

        result["safe"] = False

        result["threats"].append(validation_message)


    # Prompt injection detection
    if detect_prompt_injection(text):

        result["safe"] = False

        result["threats"].append(
            "Prompt Injection Detected"
        )


    # PII detection
    pii = detect_pii(text)

    if pii:

        result["safe"] = False

        result["pii"] = pii

        result["threats"].append(
            "Potential PII Detected"
        )


    # Secret detection
    secrets = detect_secrets(text)

    if secrets:

        result["safe"] = False

        result["secrets"] = secrets

        result["threats"].append(
            "Potential Secret/API Key Detected"
        )


    # Final security status
    if result["safe"]:

        result["message"] = "All security checks passed"

    else:

        result["message"] = (
            "Request blocked by security guardrails"
        )


    return result


# ==================================================
# SECURITY CHECK
# ==================================================

def security_check(text):

    return security_scan(text)
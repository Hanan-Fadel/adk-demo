REQUIRED_HEADINGS = [
    "When to use sub-agents",
    "When NOT to use sub-agents",
    "Parent/child prompting best practices",
    "Debugging checklist",
]

def validate_headings(text: str):
    missing = [h for h in REQUIRED_HEADINGS if h not in (text or "")]
    if missing:
        return False, f"Missing headings: {', '.join(missing)}"
    return True, "OK"

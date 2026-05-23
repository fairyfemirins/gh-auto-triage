# Auto-response logic for GitHub issues.

def respond_to_issue(owner: str, repo: str, issue_number: int, labels: list[str]) -> str:
    """Generate a response for an issue based on its labels."""
    responses = {
        "bug": "Thanks for reporting this bug! We'll investigate.",
        "enhancement": "Thanks for the suggestion! We'll review it.",
        "question": "Thanks for your question! We'll get back to you soon."
    }
    return responses.get(labels[0], "Thanks for opening this issue!")
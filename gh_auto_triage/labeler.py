# Auto-labeling logic for GitHub issues.

def label_issue(owner: str, repo: str, issue_number: int) -> list[str]:
    """Label an issue based on keywords in the title/body."""
    # TODO: Fetch issue title/body using `gh CLI`
    # TODO: Implement keyword matching
    return ["bug"]  # Placeholder
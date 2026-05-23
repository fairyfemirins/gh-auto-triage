# gh-auto-triage

Autonomous GitHub issue triage CLI.

## Features
- **Auto-Labeling**: Label issues as `bug`, `enhancement`, or `question` using keyword matching.
- **Auto-Assignment**: Assign issues to the most relevant contributor.
- **Auto-Responses**: Respond to issues with predefined messages.
- **Dry-Run Mode**: Preview actions before applying changes.

## Installation
```bash
pip install -e .
```

## Usage
```bash
# Triage a specific issue
gh-auto-triage triage --repo owner/repo --issue-number 1

# Dry run (preview changes)
gh-auto-triage triage --repo owner/repo --issue-number 1 --dry-run
```

## Development
```bash
# Install dependencies
pip install -r requirements.txt

# Run tests
python3 -m unittest tests/test_auto_triage.py
```

## License
MIT
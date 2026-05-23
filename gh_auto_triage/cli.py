#!/usr/bin/env python3

"""
gh-auto-triage: Autonomous GitHub issue triage CLI.

Features:
- Auto-label issues (bug, enhancement, question).
- Auto-assign issues to contributors.
- Auto-respond to common issue types.
"""

import click
from gh_auto_triage.labeler import label_issue
from gh_auto_triage.assigner import assign_issue
from gh_auto_triage.responder import respond_to_issue


@click.group()
def cli():
    """Autonomous GitHub issue triage CLI."""
    pass


@cli.command()
@click.option('--repo', required=True, help='GitHub repository (e.g., owner/repo)')
@click.option('--issue-number', type=int, help='Specific issue number to triage')
@click.option('--dry-run', is_flag=True, help='Preview actions without applying changes')
def triage(repo, issue_number, dry_run):
    """Triage GitHub issues autonomously."""
    owner, repo_name = repo.split('/')
    
    if issue_number:
        # Triage a single issue
        labels = label_issue(owner, repo_name, issue_number)
        assignee = assign_issue(owner, repo_name, issue_number, labels)
        response = respond_to_issue(owner, repo_name, issue_number, labels)
        
        if dry_run:
            click.echo(f"[DRY RUN] Would label issue #{issue_number}: {labels}")
            click.echo(f"[DRY RUN] Would assign issue #{issue_number} to: {assignee}")
            click.echo(f"[DRY RUN] Would respond to issue #{issue_number}: {response}")
        else:
            click.echo(f"Labeled issue #{issue_number}: {labels}")
            click.echo(f"Assigned issue #{issue_number} to: {assignee}")
            click.echo(f"Responded to issue #{issue_number}")
    else:
        # Triage all open issues
        click.echo("Triage all open issues (not yet implemented)")


if __name__ == '__main__':
    cli()
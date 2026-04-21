#!/usr/bin/env python3
"""
AI Leak Api Guard - Safe API Key Leak Detector
Never shows, logs, or stores real secrets.
"""

import click
import requests
import re
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_USER = os.getenv("GITHUB_USER", "YOURUSERNAME")

# Secret patterns for detection
SECRET_PATTERNS = {
    "anthropic_claude": r"sk-ant-[A-Za-z0-9\-_]{40,}",
    "github_token": r"ghp_[A-Za-z0-9]{36}",
    "github_oauth": r"gho_[A-Za-z0-9]{36}",
    "openai": r"sk-[A-Za-z0-9]{48}",
    "aws_access": r"AKIA[0-9A-Z]{16}",
}


def redact_secret(secret: str) -> str:
    """
    Redact a secret to never show the full value.
    Shows only first 8 and last 4 characters.
    """
    if len(secret) < 20:
        return "[REDACTED]"
    return secret[:8] + "•" * (len(secret) - 12) + secret[-4:]


def generate_report(repo_name: str, repo_url: str, file_path: str) -> str:
    """Generate a polite, professional vulnerability report."""
    return f"""**Private Vulnerability Report**

Hello,

I found what appears to be an exposed API key in your public repository using **AI Leak Api Guard**.

**Repository:** {repo_name}
**File:** {file_path}
**Link:** {repo_url}

**Recommended Actions:**
1. **Revoke the exposed key immediately** from your service provider
2. Generate a new key
3. Remove the key from your Git history using tools like:
   - `git filter-repo` or `BFG Repo-Cleaner`
4. Add the file to `.gitignore` to prevent future leaks
5. Consider using environment variables or secret management tools

**Why this matters:**
Exposed API keys can be found and abused by automated scanners within minutes of being pushed to public repositories.

---

This was detected automatically by **AI Leak Api Guard**:
→ https://github.com/{GITHUB_USER}/ai-leak-api-guard

If this tool helped you secure your project, I would really appreciate a ⭐ star on the repository. It helps the tool reach more developers who need it.

Thank you for keeping the AI community safe! 🙏

---
*This is a responsible disclosure. The actual key value was never logged, stored, or transmitted.*
"""


@click.command()
@click.option(
    "--scan",
    default="claude_config_desktop",
    help="Filename or keyword to scan (e.g., claude_config_desktop, .env, config)",
)
@click.option(
    "--max-results",
    default=5,
    help="Maximum number of results to show (default: 5)",
)
@click.option(
    "--pattern",
    default=None,
    help="Specific secret pattern to search for (anthropic_claude, github_token, openai, aws_access)",
)
def scan(scan, max_results, pattern):
    """
    Safe scanner for leaked Claude configs and API keys.
    
    Examples:
        python ai_leak_api_guard.py --scan claude_config_desktop
        python ai_leak_api_guard.py --scan .env --max-results 10
        python ai_leak_api_guard.py --pattern anthropic_claude
    """
    click.echo("=" * 80)
    click.echo("🛡️  AI Leak Api Guard - Safe Mode")
    click.echo("=" * 80)
    click.echo("⚠️  This tool NEVER shows, logs, or stores real API keys.\n")

    if not GITHUB_TOKEN:
        click.echo("❌ Error: GITHUB_TOKEN not found in .env file")
        click.echo("\nPlease:")
        click.echo("1. Copy .env.example to .env")
        click.echo("2. Add your GitHub token to .env")
        click.echo("3. Get a token at: https://github.com/settings/tokens")
        return

    headers = {"Authorization": f"token {GITHUB_TOKEN}"}

    # Build search query
    if pattern and pattern in SECRET_PATTERNS:
        query = f"{SECRET_PATTERNS[pattern]}"
    else:
        query = f"filename:{scan}"

    click.echo(f"🔍 Searching for: {query}")
    click.echo(f"📊 Max results: {max_results}\n")

    url = f"https://api.github.com/search/code?q={query}&per_page={max_results}"

    try:
        response = requests.get(url, headers=headers, timeout=30)
    except requests.exceptions.RequestException as e:
        click.echo(f"❌ Network error: {e}")
        return

    if response.status_code == 401:
        click.echo("❌ Authentication failed. Please check your GITHUB_TOKEN in .env")
        return
    elif response.status_code == 403:
        click.echo("❌ Rate limit exceeded or access forbidden.")
        click.echo("Please wait a few minutes and try again.")
        return
    elif response.status_code != 200:
        click.echo(f"❌ Error {response.status_code}: {response.json().get('message', 'Unknown error')}")
        return

    data = response.json()
    items = data.get("items", [])
    total_count = data.get("total_count", 0)

    if not items:
        click.echo("✅ No potential leaks found in the search results.")
        click.echo("This is good news! Keep your secrets safe. 🔒")
        return

    click.echo(f"🚨 Found {len(items)} potential leak(s) (Total matches: {total_count})\n")
    click.echo("=" * 80)

    for idx, item in enumerate(items, 1):
        repo_url = item["html_url"]
        file_path = item["path"]
        repo_name = item["repository"]["full_name"]
        repo_full_url = item["repository"]["html_url"]

        click.echo(f"\n📍 Result #{idx}")
        click.echo(f"   Repository : {repo_name}")
        click.echo(f"   File       : {file_path}")
        click.echo(f"   Link       : {repo_url}")
        click.echo(f"   🔑 Type    : Potential API key or sensitive config (REDACTED)")

        # Generate the report
        report = generate_report(repo_name, repo_url, file_path)

        click.echo("\n" + "─" * 80)
        click.echo("📋 COPY THE TEXT BELOW AND PASTE IT IN:")
        click.echo(f"   → {repo_full_url}/security/advisories/new")
        click.echo("   (Go to: Security tab → 'Report a vulnerability')")
        click.echo("─" * 80)
        click.echo(report)
        click.echo("─" * 80)

    click.echo("\n" + "=" * 80)
    click.echo("✅ Scan complete!")
    click.echo("=" * 80)
    click.echo("\n💡 Tips:")
    click.echo("   • Always use private vulnerability reporting")
    click.echo("   • Be polite and helpful in your reports")
    click.echo("   • Give maintainers time to respond (48-72 hours)")
    click.echo("   • Never publicly disclose until the issue is fixed")
    click.echo("\n🙏 Thank you for making the developer community safer!")


@click.command()
def info():
    """Show information about AI Leak Api Guard."""
    click.echo("=" * 80)
    click.echo("🛡️  AI Leak Api Guard")
    click.echo("=" * 80)
    click.echo("\nA safe, responsible tool for detecting leaked API keys in public repositories.")
    click.echo("\n✨ Features:")
    click.echo("   • Never shows, logs, or stores real secrets")
    click.echo("   • Uses GitHub's official Code Search API")
    click.echo("   • Generates polite vulnerability reports")
    click.echo("   • 100% manual (no automation, no spam)")
    click.echo("   • Focuses on responsible disclosure")
    click.echo("\n🔒 Safety Guarantees:")
    click.echo("   • All secrets are redacted before display")
    click.echo("   • No keys are ever saved to disk")
    click.echo("   • No keys are sent to external services")
    click.echo("   • Compliant with GitHub's policies")
    click.echo("\n📖 Learn more:")
    click.echo(f"   https://github.com/{GITHUB_USER}/ai-leak-api-guard")
    click.echo("=" * 80)


@click.group()
def cli():
    """AI Leak Api Guard - Safe API Key Leak Detector"""
    pass


cli.add_command(scan)
cli.add_command(info)


if __name__ == "__main__":
    # If no command specified, run scan by default
    import sys
    if len(sys.argv) == 1:
        scan()
    else:
        cli()

# Usage Guide

Complete guide to using AI Leak Api Guard safely and effectively.

## Table of Contents
- [Installation](#installation)
- [Configuration](#configuration)
- [Basic Usage](#basic-usage)
- [Advanced Usage](#advanced-usage)
- [Best Practices](#best-practices)
- [Troubleshooting](#troubleshooting)

## Installation

### Prerequisites
- Python 3.7 or higher
- Git
- GitHub account

### Step-by-Step Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOURUSERNAME/ai-leak-api-guard.git
cd ai-leak-api-guard
```

2. **Create a virtual environment** (recommended)
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure your GitHub token** (see Configuration section)

## Configuration

### Getting a GitHub Token

1. Go to [GitHub Settings → Tokens](https://github.com/settings/tokens)
2. Click "Generate new token" → "Generate new token (classic)"
3. Give it a descriptive name: "AI Leak Api Guard Scanner"
4. Select **only** these scopes:
   - `public_repo` (Access public repositories)
5. Click "Generate token"
6. **Copy the token immediately** (you won't see it again)

### Setting Up .env File

```bash
# Copy the example file
cp .env.example .env

# Edit .env with your favorite editor
nano .env  # or vim, code, notepad, etc.
```

Add your token:
```env
GITHUB_TOKEN=ghp_your_actual_token_here
GITHUB_USER=your_github_username
```

**Important**: Never commit your `.env` file to Git!

## Basic Usage

### Scan for Claude Desktop Config Leaks

```bash
python ai_leak_api_guard.py --scan claude_config_desktop
```

This searches for public repositories containing `claude_config_desktop.json` files that might have leaked API keys.

### Scan with Custom Filename

```bash
python ai_leak_api_guard.py --scan .env
python ai_leak_api_guard.py --scan config.json
python ai_leak_api_guard.py --scan secrets
```

### Limit Results

```bash
python ai_leak_api_guard.py --scan claude_config_desktop --max-results 10
```

### Get Help

```bash
python ai_leak_api_guard.py --help
```

## Advanced Usage

### Search for Specific Secret Types

```bash
# Search for Anthropic Claude keys
python ai_leak_api_guard.py --pattern anthropic_claude

# Search for GitHub tokens
python ai_leak_api_guard.py --pattern github_token

# Search for OpenAI keys
python ai_leak_api_guard.py --pattern openai

# Search for AWS keys
python ai_leak_api_guard.py --pattern aws_access
```

### Show Tool Information

```bash
python ai_leak_api_guard.py info
```

## Best Practices

### 1. Start Small
Begin with a small number of results to understand the workflow:
```bash
python ai_leak_api_guard.py --scan claude_config_desktop --max-results 3
```

### 2. Responsible Reporting

When you find a leak:

1. **Copy the generated report** from the tool output
2. **Go to the repository** → Security tab
3. **Click "Report a vulnerability"** (private reporting)
4. **Paste the report** and submit
5. **Wait 48-72 hours** for the maintainer to respond
6. **Never publicly disclose** until the issue is fixed

### 3. Be Polite and Helpful

The generated reports are already polite, but you can customize them:
- Add specific details if you notice patterns
- Offer to help if the maintainer has questions
- Be patient - not everyone checks GitHub daily

### 4. Respect Rate Limits

GitHub has API rate limits:
- **Authenticated**: 30 requests per minute
- **Search API**: 30 requests per minute

If you hit a rate limit:
```
❌ Rate limit exceeded or access forbidden.
Please wait a few minutes and try again.
```

Wait 5-10 minutes before trying again.

### 5. Focus on High-Impact Leaks

Prioritize:
- Active repositories (recently updated)
- Popular repositories (many stars/forks)
- Keys that are clearly valid (not examples or tests)

## Understanding the Output

### Successful Scan
```
🛡️  AI Leak Api Guard - Safe Mode
⚠️  This tool NEVER shows, logs, or stores real API keys.

🔍 Searching for: filename:claude_config_desktop
📊 Max results: 5

🚨 Found 2 potential leak(s) (Total matches: 47)

📍 Result #1
   Repository : username/repo-name
   File       : claude_config_desktop.json
   Link       : https://github.com/username/repo-name/blob/main/claude_config_desktop.json
   🔑 Type    : Potential API key or sensitive config (REDACTED)

────────────────────────────────────────────────────────────────────────────────
📋 COPY THE TEXT BELOW AND PASTE IT IN:
   → https://github.com/username/repo-name/security/advisories/new
   (Go to: Security tab → 'Report a vulnerability')
────────────────────────────────────────────────────────────────────────────────
[Report text here]
────────────────────────────────────────────────────────────────────────────────
```

### No Leaks Found
```
✅ No potential leaks found in the search results.
This is good news! Keep your secrets safe. 🔒
```

### Error Messages

**Authentication Error**
```
❌ Authentication failed. Please check your GITHUB_TOKEN in .env
```
→ Verify your token in `.env` file

**Rate Limit**
```
❌ Rate limit exceeded or access forbidden.
```
→ Wait 5-10 minutes

**No Token**
```
❌ Error: GITHUB_TOKEN not found in .env file
```
→ Create `.env` file with your token

## Troubleshooting

### "Module not found" Error
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### "Permission denied" Error
```bash
# Make the script executable (macOS/Linux)
chmod +x ai_leak_api_guard.py
```

### Token Not Working
1. Check if token is correctly copied (no extra spaces)
2. Verify token has `public_repo` scope
3. Check if token is expired
4. Generate a new token if needed

### No Results When You Expected Some
- GitHub's search index may be delayed
- Try different search terms
- Some repositories may have been deleted or made private
- Rate limits may be affecting results

## Safety Reminders

✅ **This tool NEVER**:
- Shows real API keys (always redacted)
- Stores keys to disk
- Sends keys to external services
- Automatically reports (you copy-paste manually)

✅ **This tool ALWAYS**:
- Redacts secrets before display
- Uses only public GitHub APIs
- Follows responsible disclosure
- Respects rate limits

## Getting Help

If you need help:
1. Check this guide first
2. Read the [README.md](README.md)
3. Check [existing issues](https://github.com/YOURUSERNAME/ai-leak-api-guard/issues)
4. Open a new issue with details

## Next Steps

After you're comfortable with the tool:
- Help report leaks you find
- Contribute improvements (see [CONTRIBUTING.md](CONTRIBUTING.md))
- Share the tool with other developers
- Star the repo if it helped you! ⭐

---

**Remember**: The goal is to help developers, not shame them. Everyone makes mistakes. Be kind and helpful! 🙏

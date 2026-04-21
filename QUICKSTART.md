# Quick Start Guide

Get AI Leak Api Guard running in 5 minutes!

## Prerequisites

- Python 3.7+ installed
- Git installed
- GitHub account

## Installation (3 steps)

### 1. Clone and Setup

```bash
# Clone the repository
git clone https://github.com/YOURUSERNAME/ai-leak-api-guard.git
cd ai-leak-api-guard

# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate    # macOS/Linux
venv\Scripts\activate       # Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Get GitHub Token

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Name it: "AI Leak Api Guard"
4. Select scope: `public_repo`
5. Click "Generate token"
6. **Copy the token** (you won't see it again!)

### 3. Configure

```bash
# Copy example config
cp .env.example .env

# Edit .env (use any text editor)
nano .env
```

Paste your token:
```env
GITHUB_TOKEN=ghp_your_token_here
GITHUB_USER=your_username
```

Save and close.

## First Run

```bash
python ai_leak_api_guard.py --scan claude_config_desktop --max-results 3
```

You should see:
```
🛡️  AI Leak Api Guard - Safe Mode
⚠️  This tool NEVER shows, logs, or stores real API keys.

🔍 Searching for: filename:claude_config_desktop
📊 Max results: 3
```

## What to Do When You Find a Leak

1. **Copy the generated report** from the tool output
2. **Click the link** provided (goes to the repo's security page)
3. **Click "Report a vulnerability"**
4. **Paste the report** and submit
5. **Done!** You've helped secure someone's project 🎉

## Common Commands

```bash
# Scan for Claude configs
python ai_leak_api_guard.py --scan claude_config_desktop

# Scan for .env files
python ai_leak_api_guard.py --scan .env

# Limit results
python ai_leak_api_guard.py --scan claude_config_desktop --max-results 10

# Search for specific key types
python ai_leak_api_guard.py --pattern anthropic_claude

# Get help
python ai_leak_api_guard.py --help

# Show tool info
python ai_leak_api_guard.py info
```

## Troubleshooting

### "GITHUB_TOKEN not found"
→ Make sure you created `.env` file and added your token

### "Authentication failed"
→ Check your token is correct (no extra spaces)

### "Rate limit exceeded"
→ Wait 5-10 minutes and try again

### "Module not found"
→ Make sure virtual environment is activated and dependencies are installed:
```bash
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## Next Steps

- Read [USAGE.md](USAGE.md) for detailed usage
- Check [CONTRIBUTING.md](CONTRIBUTING.md) to contribute
- Star the repo if it helped you! ⭐

## Safety Reminder

✅ This tool **NEVER**:
- Shows real API keys
- Stores keys anywhere
- Automatically reports (you do it manually)

✅ This tool **ALWAYS**:
- Redacts all secrets
- Uses only public APIs
- Follows responsible disclosure

---

**Questions?** Open an issue or check the [full documentation](README.md).

Happy hunting! 🛡️

# Installation Guide

Complete installation instructions for AI Leak Api Guard on all platforms.

## Table of Contents
- [Prerequisites](#prerequisites)
- [Windows Installation](#windows-installation)
- [macOS Installation](#macos-installation)
- [Linux Installation](#linux-installation)
- [Verification](#verification)
- [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before installing, make sure you have:

- **Python 3.7 or higher** installed
- **Git** installed
- **GitHub account** (for API token)
- **Internet connection**

### Check Your Python Version

```bash
python --version
# or
python3 --version
```

Should show: `Python 3.7.x` or higher

---

## Windows Installation

### Step 1: Install Python (if needed)

1. Download from [python.org](https://www.python.org/downloads/)
2. Run installer
3. ✅ **Check "Add Python to PATH"**
4. Click "Install Now"

### Step 2: Install Git (if needed)

1. Download from [git-scm.com](https://git-scm.com/download/win)
2. Run installer with default settings

### Step 3: Clone the Repository

```bash
# Open Command Prompt or PowerShell
cd Desktop
git clone https://github.com/YOURUSERNAME/ai-leak-api-guard.git
cd ai-leak-api-guard
```

### Step 4: Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` in your prompt.

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure

```bash
copy .env.example .env
notepad .env
```

Add your GitHub token (see [Getting a Token](#getting-a-github-token))

### Step 7: Verify Installation

```bash
python verify_setup.py
```

---

## macOS Installation

### Step 1: Install Homebrew (if needed)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### Step 2: Install Python and Git

```bash
brew install python3 git
```

### Step 3: Clone the Repository

```bash
cd ~/Desktop
git clone https://github.com/YOURUSERNAME/ai-leak-api-guard.git
cd ai-leak-api-guard
```

### Step 4: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your prompt.

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure

```bash
cp .env.example .env
nano .env
# or use: open -e .env
```

Add your GitHub token (see [Getting a Token](#getting-a-github-token))

Press `Ctrl+X`, then `Y`, then `Enter` to save in nano.

### Step 7: Verify Installation

```bash
python verify_setup.py
```

---

## Linux Installation

### Step 1: Install Python and Git

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv git
```

**Fedora:**
```bash
sudo dnf install python3 python3-pip git
```

**Arch:**
```bash
sudo pacman -S python python-pip git
```

### Step 2: Clone the Repository

```bash
cd ~/Desktop
git clone https://github.com/YOURUSERNAME/ai-leak-api-guard.git
cd ai-leak-api-guard
```

### Step 3: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your prompt.

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure

```bash
cp .env.example .env
nano .env
# or use: vim .env
```

Add your GitHub token (see [Getting a Token](#getting-a-github-token))

### Step 6: Make Script Executable (optional)

```bash
chmod +x ai_leak_api_guard.py
```

### Step 7: Verify Installation

```bash
python verify_setup.py
```

---

## Getting a GitHub Token

### Step-by-Step

1. **Go to GitHub Settings**
   - Visit: https://github.com/settings/tokens
   - Or: GitHub → Settings → Developer settings → Personal access tokens

2. **Generate New Token**
   - Click "Generate new token" → "Generate new token (classic)"
   - Or use "Fine-grained tokens" (recommended)

3. **Configure Token**
   - **Name**: "AI Leak Api Guard"
   - **Expiration**: Choose (90 days recommended)
   - **Scopes** (for classic token):
     - ✅ `public_repo` (Access public repositories)
   - **Permissions** (for fine-grained token):
     - Repository access: "Public Repositories (read-only)"
     - Permissions: "Contents" (read), "Metadata" (read)

4. **Generate and Copy**
   - Click "Generate token"
   - **Copy the token immediately** (you won't see it again!)
   - It looks like: `ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

5. **Add to .env File**
   ```env
   GITHUB_TOKEN=ghp_your_actual_token_here
   GITHUB_USER=your_github_username
   ```

---

## Verification

### Run Verification Script

```bash
python verify_setup.py
```

Should show:
```
✅ Python version: 3.x.x (OK)
✅ Main script (ai_leak_api_guard.py) found
✅ Package 'click' installed
✅ Package 'requests' installed
✅ .env file found
✅ GITHUB_TOKEN configured
✅ All key documentation files present

🎉 All checks passed! You're ready to use AI Leak Api Guard.
```

### Test Run

```bash
python ai_leak_api_guard.py --help
```

Should show the help message.

### First Scan

```bash
python ai_leak_api_guard.py --scan claude_config_desktop --max-results 3
```

Should search GitHub and show results (or "No leaks found").

---

## Troubleshooting

### "python: command not found"

**Solution**: Use `python3` instead:
```bash
python3 --version
python3 -m venv venv
```

### "pip: command not found"

**Solution**: Use `python -m pip`:
```bash
python -m pip install -r requirements.txt
```

### "Permission denied" (Linux/macOS)

**Solution**: Don't use `sudo` with pip in venv. Make sure venv is activated:
```bash
source venv/bin/activate  # Should see (venv) in prompt
pip install -r requirements.txt
```

### "Module not found" when running

**Solution**: Activate virtual environment:
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### "GITHUB_TOKEN not found"

**Solution**: 
1. Check `.env` file exists: `ls -la .env` (macOS/Linux) or `dir .env` (Windows)
2. Check it has your token: `cat .env` (macOS/Linux) or `type .env` (Windows)
3. Make sure no extra spaces around the `=`

### "Authentication failed"

**Solution**:
1. Check token is correct (no extra spaces)
2. Verify token hasn't expired
3. Ensure token has `public_repo` scope
4. Try generating a new token

### Virtual environment won't activate (Windows)

**Solution**: PowerShell execution policy issue:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\activate
```

### SSL Certificate Error

**Solution**: Update certificates:
```bash
pip install --upgrade certifi
```

---

## Post-Installation

### Next Steps

1. ✅ Read [QUICKSTART.md](QUICKSTART.md)
2. ✅ Read [USAGE.md](USAGE.md)
3. ✅ Read [ETHICS.md](ETHICS.md)
4. ✅ Run your first scan
5. ✅ Star the repo if it helps! ⭐

### Keeping Updated

```bash
cd ai-leak-api-guard
git pull origin main
pip install -r requirements.txt --upgrade
```

### Uninstalling

```bash
# Deactivate virtual environment
deactivate

# Remove directory
cd ..
rm -rf ai-leak-api-guard  # macOS/Linux
# or
rmdir /s ai-leak-api-guard  # Windows
```

---

## Getting Help

If you're still having issues:

1. Check [FAQ.md](FAQ.md)
2. Check [existing issues](https://github.com/YOURUSERNAME/ai-leak-api-guard/issues)
3. Open a new issue with:
   - Your OS and version
   - Python version
   - Error message
   - Steps you tried

---

**Installation complete!** 🎉

Ready to start? See [QUICKSTART.md](QUICKSTART.md)

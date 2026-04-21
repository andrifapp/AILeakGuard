# 🛡️ AI Leak Api Guard

**Responsible & safe detector for leaked API keys** (especially Claude `sk-ant-` keys in `claude_config_desktop.json`).

Built with **Gitleaks** — the industry-standard secret scanner.

**Never shows, logs, or stores real secrets** — even to you.

---

## 🛡️ Safety & Legal Guarantees
- 100% compliant with GitHub's Acceptable Use Policy and Coordinated Disclosure guidelines.
- Only public Code Search API + official "Report a vulnerability" feature.
- Manual copy-paste only (no bots, no spam, no auto-issues).
- Zero keys are ever exposed or saved.
- Focus: Help developers secure their projects responsibly.

---

## ✨ Features

- Scan your own repo (recommended first)
- Scan public repos responsibly (Claude configs + common keys)
- **Never shows, logs, or stores any real secret** (even to you)
- Only shows redacted version: `sk-ant-api-••••••••••••••••••••abcd`
- Generates ready-to-paste **private vulnerability report**
- Politely asks for a GitHub star/review after helping the owner
- 100% legal & responsible disclosure only
- Super lightweight (Python + CLI)

---

## 🚀 Quick Start

```bash
git clone https://github.com/YOURUSERNAME/ai-leak-api-guard.git
cd ai-leak-api-guard
python -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your GitHub token (minimal scopes)
python ai_leak_api_guard.py --help
```

### First Run
```bash
# Scan for Claude config leaks (safe mode)
python ai_leak_api_guard.py --scan claude_config_desktop --max-results 5
```

---

## 📋 Installation Steps

### 1. Get a GitHub Token
1. Go to [GitHub → Settings → Tokens](https://github.com/settings/tokens)
2. Click "Generate new token (classic)" or "Fine-grained token"
3. Select only these permissions:
   - `public_repo` (read access to public repositories)
   - Or for fine-grained: "Read access to code and metadata"
4. Copy the token

### 2. Configure the tool
```bash
cp .env.example .env
# Edit .env and paste your token
```

### 3. Run your first scan
```bash
python ai_leak_api_guard.py --scan claude_config_desktop --max-results 3
```

---

## 🔧 Usage

```bash
# Scan for Claude Desktop config leaks
python ai_leak_api_guard.py --scan claude_config_desktop

# Scan for specific patterns
python ai_leak_api_guard.py --scan "sk-ant-" --max-results 10

# Get help
python ai_leak_api_guard.py --help
```

---

## 📖 How It Works

1. **Search**: Uses GitHub's public Code Search API to find potential leaks
2. **Redact**: Automatically redacts all secrets before showing anything
3. **Report**: Generates a polite, ready-to-paste private vulnerability report
4. **Manual**: You copy-paste the report to GitHub's "Report a vulnerability" feature

**No automation, no spam, no bots** — just responsible disclosure.

---

## 🤝 Contributing

Pull requests are welcome! Especially:
- Adding more secret patterns
- Improving the CLI interface
- Creating a GitHub Action version
- Better documentation

---

## 📜 License

MIT License — feel free to fork and improve.

---

## 🙏 Acknowledgments

Made with ❤️ for the AI developer community.

If this tool helped you or someone else stay safe, please consider giving it a ⭐ star!

---

## 🔒 Security

See [SECURITY.md](SECURITY.md) for our security policy and how to report vulnerabilities in this tool itself.

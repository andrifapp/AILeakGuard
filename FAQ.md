# Frequently Asked Questions (FAQ)

## General Questions

### What is AI Leak Api Guard?
AI Leak Api Guard is a safe, responsible tool for detecting leaked API keys (especially Claude/Anthropic keys) in public GitHub repositories. It helps developers discover and fix security issues before they can be exploited.

### Is this tool legal?
Yes, 100% legal. It:
- Only uses GitHub's public Code Search API
- Follows GitHub's Terms of Service
- Implements responsible disclosure practices
- Never accesses private data or bypasses security

### Is this tool safe?
Yes, completely safe. It:
- Never shows real API keys (always redacted)
- Never stores keys anywhere
- Never sends keys to external services
- Only generates manual reports (no automation)

### Why was this tool created?
Developers accidentally leak API keys in public repositories all the time. This tool helps:
- Detect these leaks responsibly
- Notify developers privately
- Build awareness about API key security
- Protect the Claude/AI developer community

## Usage Questions

### Do I need a GitHub account?
Yes, you need a GitHub account to:
- Generate a personal access token
- Use GitHub's Code Search API
- Report vulnerabilities to repository owners

### Why do I need a GitHub token?
GitHub's API requires authentication for:
- Higher rate limits (30 requests/min vs 10 requests/min)
- Access to Code Search API
- Better search results

Your token only needs `public_repo` (read-only) access.

### How many searches can I do?
GitHub's rate limits:
- **30 requests per minute** (authenticated)
- **30 Code Search requests per minute**

If you hit the limit, wait 5-10 minutes.

### Can I scan private repositories?
No, and by design. This tool:
- Only searches public repositories
- Only uses public APIs
- Respects privacy boundaries

### What types of secrets can it detect?
Currently detects:
- Anthropic Claude keys (`sk-ant-...`)
- GitHub tokens (`ghp_...`, `gho_...`)
- OpenAI keys (`sk-...`)
- AWS access keys (`AKIA...`)

More patterns can be added via contributions.

## Security Questions

### Does the tool store the keys it finds?
**No, never.** The tool:
- Redacts keys before display
- Never writes keys to disk
- Never logs keys
- Never sends keys anywhere

### Can I see the actual key values?
**No.** Keys are always redacted to show only:
- First 8 characters
- Dots in the middle
- Last 4 characters

Example: `sk-ant-api-••••••••••••••••••••abcd`

### What if I accidentally see a real key?
If you somehow see a real key:
1. Do NOT use it
2. Do NOT share it
3. Report it immediately using the tool
4. Forget about it

### Is my GitHub token safe?
Yes, if you:
- Store it only in `.env` file (never commit it)
- Use minimal permissions (`public_repo` only)
- Keep `.env` in `.gitignore`
- Regenerate it if compromised

### What if someone misuses this tool?
Misuse is:
- Against our ethics guidelines
- Potentially illegal
- Harmful to the community

Report misuse to:
- Repository maintainers
- GitHub Support
- Relevant authorities if severe

## Reporting Questions

### How do I report a leak I find?
1. Run the tool
2. Copy the generated report
3. Go to the repository's Security tab
4. Click "Report a vulnerability"
5. Paste the report and submit

### What if the repository doesn't have vulnerability reporting?
Try:
- Checking for SECURITY.md file
- Looking for contact email in README
- Opening a private issue (if possible)
- Contacting the owner directly

### How long should I wait for a response?
- **48-72 hours**: Initial response expected
- **7 days**: Follow up if no response
- **30 days**: Try alternative contact methods
- **90 days**: Consider escalation

### What if the maintainer ignores me?
1. Try alternative contact (email, LinkedIn)
2. Report to the service provider (e.g., Anthropic)
3. Contact GitHub Support if critical
4. Document all attempts

### Should I ask for a star/review?
The tool includes a polite request in the report. This is:
- Optional (maintainers can ignore it)
- After helping them (not before)
- Not pushy or demanding
- Common practice in open source

## Technical Questions

### What programming language is it written in?
Python 3.7+, chosen for:
- Easy to read and modify
- Great libraries (requests, click, PyGithub)
- Cross-platform compatibility
- Popular in security tools

### Can I use this in CI/CD?
Not yet, but planned features include:
- GitHub Action for pre-commit checks
- GitLab CI integration
- Pre-push hooks

### Can I add more secret patterns?
Yes! See [CONTRIBUTING.md](CONTRIBUTING.md) for how to:
- Add patterns to `SECRET_PATTERNS`
- Test your additions
- Submit a pull request

### Does it work on Windows/Mac/Linux?
Yes, it's cross-platform. Tested on:
- Windows 10/11
- macOS (Intel and Apple Silicon)
- Linux (Ubuntu, Debian, Fedora)

### Can I run it without installing Python?
Not currently, but future plans include:
- Standalone executables
- Docker container
- Web interface

## Ethical Questions

### Is it ethical to search for leaked keys?
Yes, when done responsibly:
- Private reporting only
- No exploitation of keys
- Helping developers fix issues
- Following disclosure guidelines

See [ETHICS.md](ETHICS.md) for full guidelines.

### What if I find a key and want to test it?
**Don't.** Testing a leaked key:
- Is unethical
- May be illegal
- Could cause harm
- Violates our guidelines

Just report it.

### Can I create a public database of leaks?
**No.** This would:
- Expose sensitive information
- Enable malicious use
- Violate privacy
- Harm developers

### What if I find a leak in a competitor's code?
Report it the same way:
- Privately and professionally
- Without competitive advantage
- Following ethical guidelines
- Treating them as you'd want to be treated

## Contribution Questions

### How can I contribute?
Many ways:
- Report bugs
- Suggest features
- Add secret patterns
- Improve documentation
- Share the tool
- Star the repository

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

### I found a bug, what should I do?
1. Check if it's already reported
2. Create a new issue with:
   - Clear description
   - Steps to reproduce
   - Expected vs actual behavior
   - Your environment

### I have a feature idea
Great! Open an issue with:
- Description of the feature
- Why it would be useful
- Possible implementation ideas

### Can I fork and modify this tool?
Yes! It's MIT licensed, so you can:
- Fork it
- Modify it
- Use it commercially
- Just keep the license and attribution

## Troubleshooting

### "Module not found" error
```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### "Authentication failed" error
- Check `.env` file exists
- Verify token is correct (no spaces)
- Ensure token has `public_repo` scope
- Try generating a new token

### "Rate limit exceeded" error
- Wait 5-10 minutes
- Reduce `--max-results`
- Check you're using authenticated requests

### No results when I expect some
- GitHub's search index may be delayed
- Try different search terms
- Some repos may have been deleted
- Rate limits may affect results

### Tool is slow
- GitHub's API can be slow sometimes
- Reduce `--max-results`
- Check your internet connection
- Try again later

## Community Questions

### Where can I get help?
- Read the documentation (README, USAGE, etc.)
- Check existing GitHub issues
- Open a new issue
- Join discussions

### How can I stay updated?
- Star the repository
- Watch for releases
- Follow on social media
- Join the community

### Can I share this tool?
Yes, please do! Share on:
- Reddit (r/ClaudeAI, r/github, r/programming)
- Twitter/X
- LinkedIn
- Dev.to
- Your blog

### How can I support the project?
- Star the repository ⭐
- Share with others
- Contribute code or docs
- Report bugs
- Help other users
- Sponsor (if available)

## Still Have Questions?

- Check the [README.md](README.md)
- Read [USAGE.md](USAGE.md)
- See [ETHICS.md](ETHICS.md)
- Open an issue with the `question` label

---

**Didn't find your answer?** Open an issue and we'll add it to this FAQ!

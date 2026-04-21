# Contributing to AI Leak Api Guard

Thank you for your interest in contributing to AI Leak Api Guard! This project aims to help developers secure their repositories by detecting leaked API keys responsibly.

## Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](https://www.contributor-covenant.org/version/2/1/code_of_conduct/). By participating, you are expected to uphold this code.

### Our Standards

**Positive behavior includes:**
- Being respectful and inclusive
- Accepting constructive criticism gracefully
- Focusing on what's best for the community
- Showing empathy towards others

**Unacceptable behavior includes:**
- Harassment, trolling, or insulting comments
- Publishing others' private information without permission
- Using leaked keys found by this tool for malicious purposes
- Any conduct that could reasonably be considered inappropriate

## How to Contribute

### Reporting Bugs

If you find a bug:
1. Check if it's already reported in [Issues](https://github.com/YOURUSERNAME/ai-leak-api-guard/issues)
2. If not, create a new issue with:
   - Clear title and description
   - Steps to reproduce
   - Expected vs actual behavior
   - Your environment (OS, Python version)

### Suggesting Features

We welcome feature suggestions! Please:
1. Check existing issues first
2. Create a new issue with the `enhancement` label
3. Describe the feature and why it would be useful
4. Consider implementation details if possible

### Pull Requests

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/your-feature-name`
3. **Make your changes**:
   - Follow the existing code style
   - Add comments for complex logic
   - Ensure no real secrets are ever logged or displayed
4. **Test your changes**:
   - Run the tool with various inputs
   - Verify redaction works correctly
5. **Commit with clear messages**: `git commit -m "Add feature: description"`
6. **Push to your fork**: `git push origin feature/your-feature-name`
7. **Open a Pull Request** with:
   - Clear description of changes
   - Reference any related issues
   - Screenshots if applicable

### Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR-USERNAME/ai-leak-api-guard.git
cd ai-leak-api-guard

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env
# Add your GitHub token to .env

# Run the tool
python ai_leak_api_guard.py --help
```

### Code Style

- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add docstrings to functions
- Keep functions focused and small
- Comment complex logic

### Security Guidelines

**CRITICAL**: This is a security tool. All contributions must:
- Never log, store, or transmit real API keys
- Always redact secrets before display
- Use only public APIs
- Follow responsible disclosure practices
- Not enable any form of automated mass reporting

### Areas We Need Help

- 🔍 Adding more secret patterns (AWS, Azure, etc.)
- 🎨 Improving CLI interface and output formatting
- 📚 Better documentation and examples
- 🧪 Adding tests
- 🚀 Creating a GitHub Action version
- 🌍 Internationalization
- 🐛 Bug fixes and performance improvements

### Testing

Before submitting a PR:
1. Test with various search queries
2. Verify redaction works correctly
3. Check that no real secrets are displayed
4. Test error handling (invalid tokens, rate limits, etc.)

### Questions?

Feel free to:
- Open an issue with the `question` label
- Start a discussion in GitHub Discussions
- Reach out to maintainers

## Recognition

Contributors will be:
- Listed in the README
- Credited in release notes
- Appreciated by the community! 🙏

Thank you for helping make the developer community safer! 🛡️

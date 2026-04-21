# Changelog

All notable changes to AI Leak Api Guard will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-04-21

### Added
- Initial release of AI Leak Api Guard
- Core scanning functionality for public GitHub repositories
- Support for multiple secret patterns:
  - Anthropic Claude keys (`sk-ant-`)
  - GitHub tokens (`ghp_`, `gho_`)
  - OpenAI keys (`sk-`)
  - AWS access keys (`AKIA`)
- Automatic secret redaction (never shows real keys)
- Private vulnerability report generation
- CLI interface with Click
- Configuration via `.env` file
- Comprehensive documentation:
  - README.md
  - USAGE.md
  - QUICKSTART.md
  - ETHICS.md
  - CONTRIBUTING.md
  - SECURITY.md
  - FAQ.md
- MIT License
- Safety guarantees (no key storage, logging, or transmission)
- Rate limit handling
- Error handling for common issues
- Professional report templates
- GitHub token authentication
- Customizable search queries
- Result limiting options

### Security
- All secrets are redacted before display
- No keys are ever stored to disk
- No keys are transmitted to external services
- Only uses public GitHub APIs
- Follows responsible disclosure practices

## [Unreleased]

### Planned Features
- GitHub Action for CI/CD integration
- Pre-commit hook support
- Web interface
- Docker container
- Standalone executables
- More secret patterns (Azure, GCP, etc.)
- Batch scanning capabilities
- Export reports to file
- Statistics and analytics
- Integration with secret management tools

### Under Consideration
- GitLab support
- Bitbucket support
- Self-hosted Git server support
- Slack/Discord notifications
- API for programmatic access
- Browser extension
- VS Code extension

---

## Version History

### Version Numbering
- **Major (X.0.0)**: Breaking changes
- **Minor (0.X.0)**: New features, backwards compatible
- **Patch (0.0.X)**: Bug fixes, minor improvements

### Release Notes Format
Each release includes:
- **Added**: New features
- **Changed**: Changes to existing functionality
- **Deprecated**: Soon-to-be removed features
- **Removed**: Removed features
- **Fixed**: Bug fixes
- **Security**: Security improvements

---

## How to Upgrade

### From Source
```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

### Check Your Version
```bash
python ai_leak_api_guard.py info
```

---

## Contributing to Changelog

When contributing, please:
1. Add your changes to the `[Unreleased]` section
2. Follow the format above
3. Include issue/PR numbers if applicable
4. Be clear and concise

Example:
```markdown
### Added
- New secret pattern for Azure keys (#123)
```

---

**Note**: This project is actively maintained. Check back for updates!

# Architecture Documentation

This document describes the technical architecture of AI Leak Api Guard.

## Overview

AI Leak Api Guard is a command-line tool built in Python that uses GitHub's Code Search API to find potentially leaked API keys in public repositories, then helps users report these leaks responsibly.

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         User                                 │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ CLI Commands
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  ai_leak_api_guard.py                        │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  CLI Interface (Click)                                │  │
│  │  - scan command                                       │  │
│  │  - info command                                       │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Core Logic                                           │  │
│  │  - Search query builder                               │  │
│  │  - Secret pattern matching                            │  │
│  │  - Redaction engine                                   │  │
│  │  - Report generator                                   │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ HTTPS API Calls
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              GitHub Code Search API                          │
│              (api.github.com/search/code)                    │
└─────────────────────────────────────────────────────────────┘
```

## Components

### 1. CLI Interface (`click` library)
- **Purpose**: Provide user-friendly command-line interface
- **Commands**:
  - `scan`: Main scanning functionality
  - `info`: Display tool information
- **Options**:
  - `--scan`: Specify search query
  - `--max-results`: Limit number of results
  - `--pattern`: Search for specific secret types

### 2. Configuration Management (`python-dotenv`)
- **Purpose**: Securely load environment variables
- **Files**:
  - `.env`: User's GitHub token and settings
  - `.env.example`: Template for configuration
- **Variables**:
  - `GITHUB_TOKEN`: GitHub Personal Access Token
  - `GITHUB_USER`: GitHub username for attribution

### 3. Secret Pattern Matching (regex)
- **Purpose**: Identify potential API keys
- **Patterns**:
  ```python
  SECRET_PATTERNS = {
      "anthropic_claude": r"sk-ant-[A-Za-z0-9\-_]{40,}",
      "github_token": r"ghp_[A-Za-z0-9]{36}",
      "github_oauth": r"gho_[A-Za-z0-9]{36}",
      "openai": r"sk-[A-Za-z0-9]{48}",
      "aws_access": r"AKIA[0-9A-Z]{16}",
  }
  ```

### 4. Redaction Engine
- **Purpose**: Never expose real secrets
- **Algorithm**:
  ```python
  def redact_secret(secret: str) -> str:
      if len(secret) < 20:
          return "[REDACTED]"
      return secret[:8] + "•" * (len(secret) - 12) + secret[-4:]
  ```
- **Example**: `sk-ant-api-01234567890abcdef` → `sk-ant-ap••••••••••••••cdef`

### 5. GitHub API Client (`requests` library)
- **Purpose**: Communicate with GitHub's API
- **Endpoints Used**:
  - `GET /search/code`: Search for files/content
- **Authentication**: Bearer token (Personal Access Token)
- **Rate Limits**: 30 requests/minute (authenticated)

### 6. Report Generator
- **Purpose**: Create professional vulnerability reports
- **Template**: Markdown-formatted text
- **Includes**:
  - Repository information
  - File location
  - Remediation steps
  - Tool attribution
  - Polite star request

## Data Flow

```
1. User runs command
   └─> python ai_leak_api_guard.py --scan claude_config_desktop

2. Load configuration
   └─> Read .env file
   └─> Validate GITHUB_TOKEN

3. Build search query
   └─> Construct GitHub Code Search query
   └─> Add filters and limits

4. Execute API request
   └─> Send authenticated request to GitHub
   └─> Handle rate limits and errors

5. Process results
   └─> Parse JSON response
   └─> Extract repository and file information
   └─> Redact any visible secrets

6. Generate reports
   └─> Create vulnerability report for each result
   └─> Format with markdown

7. Display to user
   └─> Show redacted information
   └─> Provide copy-paste ready reports
   └─> Include instructions for reporting
```

## Security Architecture

### Defense in Depth

1. **Input Layer**
   - Validate GitHub token format
   - Sanitize search queries
   - Limit result counts

2. **Processing Layer**
   - Redact secrets before any display
   - Never log sensitive data
   - No persistent storage of keys

3. **Output Layer**
   - Double-check redaction
   - Format reports safely
   - Provide clear instructions

### Security Guarantees

```
┌─────────────────────────────────────────────────────────────┐
│                    Security Boundaries                       │
├─────────────────────────────────────────────────────────────┤
│  ✅ Public API only (no private repo access)                │
│  ✅ Read-only operations (no writes to GitHub)              │
│  ✅ No key storage (memory only, immediately redacted)      │
│  ✅ No key transmission (never sent anywhere)               │
│  ✅ No key logging (not in logs, files, or console)         │
│  ✅ Manual reporting (no automation)                         │
└─────────────────────────────────────────────────────────────┘
```

## Error Handling

### Error Types and Responses

1. **Authentication Errors (401)**
   - Invalid or missing GitHub token
   - Response: Clear message to check `.env` file

2. **Rate Limit Errors (403)**
   - Too many requests
   - Response: Wait time suggestion

3. **Network Errors**
   - Connection timeout
   - Response: Retry suggestion

4. **API Errors (4xx, 5xx)**
   - GitHub API issues
   - Response: Error message with status code

5. **Configuration Errors**
   - Missing `.env` file
   - Response: Setup instructions

## Performance Considerations

### Rate Limiting
- GitHub allows 30 Code Search requests/minute
- Tool respects these limits
- No automatic retry (user must wait)

### Response Time
- Typical search: 1-3 seconds
- Depends on GitHub API response time
- Network latency affects performance

### Memory Usage
- Minimal (< 50MB typical)
- No caching of results
- Immediate garbage collection

## Extensibility

### Adding New Secret Patterns

```python
# In ai_leak_api_guard.py
SECRET_PATTERNS = {
    # Existing patterns...
    "new_service": r"pattern_regex_here",
}
```

### Adding New Commands

```python
@click.command()
def new_command():
    """Description of new command"""
    # Implementation
    pass

cli.add_command(new_command)
```

### Custom Report Templates

```python
def generate_custom_report(repo_name, file_path):
    return f"""
    Custom report format here
    """
```

## Dependencies

### Core Dependencies
- **click**: CLI framework
- **requests**: HTTP client
- **python-dotenv**: Environment variable management
- **PyGithub**: GitHub API wrapper (optional, for future features)

### Dependency Graph
```
ai_leak_api_guard.py
├── click (CLI)
├── requests (HTTP)
├── python-dotenv (Config)
├── re (Regex, built-in)
└── os (File system, built-in)
```

## Testing Strategy

### Manual Testing
1. Test with valid GitHub token
2. Test with invalid token
3. Test with various search queries
4. Test rate limit handling
5. Test error scenarios

### Future Automated Testing
- Unit tests for redaction
- Integration tests for API calls
- Mock GitHub API responses
- Test secret pattern matching

## Deployment

### Installation Methods

1. **From Source** (current)
   ```bash
   git clone https://github.com/user/ai-leak-api-guard.git
   cd ai-leak-api-guard
   pip install -r requirements.txt
   ```

2. **Via pip** (planned)
   ```bash
   pip install ai-leak-api-guard
   ```

3. **Standalone Executable** (planned)
   - PyInstaller bundle
   - No Python installation required

## Future Architecture Enhancements

### Planned Features

1. **GitHub Action**
   - Run as CI/CD step
   - Scan own repository
   - Prevent commits with secrets

2. **Web Interface**
   - Browser-based scanning
   - No local installation
   - OAuth authentication

3. **Database Layer**
   - Track reported leaks (anonymized)
   - Statistics and analytics
   - No storage of actual keys

4. **Plugin System**
   - Custom secret patterns
   - Custom report templates
   - Integration with other tools

## Compliance

### GitHub API Terms
- Uses only public APIs
- Respects rate limits
- No scraping or automation
- Follows best practices

### Data Privacy
- No personal data collection
- No analytics or tracking
- No external data transmission
- GDPR compliant

## Monitoring and Logging

### Current Logging
- Minimal console output
- No file logging
- No external logging services

### Future Logging
- Optional verbose mode
- Anonymized usage statistics
- Error reporting (opt-in)

## Conclusion

AI Leak Api Guard is designed with security, simplicity, and responsibility as core principles. The architecture ensures that no secrets are ever exposed while providing a useful tool for the developer community.

---

*This document is maintained alongside the codebase. Last updated: 2026-04-21*

#!/usr/bin/env python3
"""
Setup Verification Script for AI Leak Api Guard
Checks if everything is properly configured before first use.
"""

import os
import sys
from pathlib import Path


def print_header(text):
    """Print a formatted header."""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70)


def print_check(passed, message):
    """Print a check result."""
    symbol = "✅" if passed else "❌"
    print(f"{symbol} {message}")
    return passed


def check_python_version():
    """Check if Python version is 3.7 or higher."""
    version = sys.version_info
    passed = version.major == 3 and version.minor >= 7
    print_check(
        passed,
        f"Python version: {version.major}.{version.minor}.{version.micro}"
        + (" (OK)" if passed else " (Need 3.7+)")
    )
    return passed


def check_file_exists(filepath, description):
    """Check if a file exists."""
    exists = Path(filepath).exists()
    print_check(exists, f"{description}: {filepath}")
    return exists


def check_dependencies():
    """Check if required packages are installed."""
    required = ["click", "requests", "dotenv"]
    all_installed = True
    
    for package in required:
        try:
            if package == "dotenv":
                __import__("dotenv")
            else:
                __import__(package)
            print_check(True, f"Package '{package}' installed")
        except ImportError:
            print_check(False, f"Package '{package}' NOT installed")
            all_installed = False
    
    return all_installed


def check_env_file():
    """Check if .env file exists and has required variables."""
    env_exists = Path(".env").exists()
    
    if not env_exists:
        print_check(False, ".env file NOT found")
        print("   → Copy .env.example to .env and add your GitHub token")
        return False
    
    print_check(True, ".env file found")
    
    # Check if it has content
    with open(".env", "r") as f:
        content = f.read()
    
    has_token = "GITHUB_TOKEN=" in content and "xxxx" not in content
    print_check(
        has_token,
        "GITHUB_TOKEN configured" if has_token else "GITHUB_TOKEN not configured"
    )
    
    if not has_token:
        print("   → Add your GitHub token to .env file")
        print("   → Get one at: https://github.com/settings/tokens")
    
    return has_token


def check_main_script():
    """Check if main script is executable."""
    script_exists = Path("ai_leak_api_guard.py").exists()
    print_check(script_exists, "Main script (ai_leak_api_guard.py) found")
    return script_exists


def check_documentation():
    """Check if key documentation files exist."""
    docs = [
        "README.md",
        "QUICKSTART.md",
        "USAGE.md",
        "SECURITY.md",
        "ETHICS.md"
    ]
    
    all_exist = True
    for doc in docs:
        exists = Path(doc).exists()
        if not exists:
            print_check(False, f"Documentation: {doc}")
            all_exist = False
    
    if all_exist:
        print_check(True, "All key documentation files present")
    
    return all_exist


def main():
    """Run all verification checks."""
    print_header("AI Leak Api Guard - Setup Verification")
    print("\nThis script checks if your installation is ready to use.\n")
    
    checks = []
    
    # Check Python version
    print_header("1. Python Environment")
    checks.append(check_python_version())
    
    # Check required files
    print_header("2. Required Files")
    checks.append(check_main_script())
    checks.append(check_file_exists("requirements.txt", "Requirements file"))
    checks.append(check_file_exists(".gitignore", "Git ignore file"))
    
    # Check dependencies
    print_header("3. Python Dependencies")
    checks.append(check_dependencies())
    
    # Check configuration
    print_header("4. Configuration")
    checks.append(check_file_exists(".env.example", "Example config"))
    checks.append(check_env_file())
    
    # Check documentation
    print_header("5. Documentation")
    checks.append(check_documentation())
    
    # Summary
    print_header("Summary")
    
    passed = sum(checks)
    total = len(checks)
    
    print(f"\nPassed: {passed}/{total} checks")
    
    if passed == total:
        print("\n🎉 All checks passed! You're ready to use AI Leak Api Guard.")
        print("\nNext steps:")
        print("  1. Run: python ai_leak_api_guard.py --help")
        print("  2. Try: python ai_leak_api_guard.py --scan claude_config_desktop --max-results 3")
        print("  3. Read: QUICKSTART.md for detailed instructions")
        return 0
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("  • Install dependencies: pip install -r requirements.txt")
        print("  • Create .env file: cp .env.example .env")
        print("  • Add GitHub token to .env file")
        print("\nFor help, see: QUICKSTART.md or README.md")
        return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\nVerification cancelled.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error during verification: {e}")
        sys.exit(1)

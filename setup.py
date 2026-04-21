"""
Setup script for AI Leak Api Guard
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="ai-leak-api-guard",
    version="1.0.0",
    author="AI Leak Api Guard Contributors",
    description="Safe, responsible Claude & API key leak detector",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/YOURUSERNAME/ai-leak-api-guard",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Security",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.7",
    install_requires=[
        "click>=8.0.0",
        "requests>=2.28.0",
        "PyGithub>=1.59.0",
        "python-dotenv>=1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "ai-leak-api-guard=ai_leak_api_guard:cli",
        ],
    },
)

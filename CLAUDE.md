# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a sentry-automation project that appears to be in initial setup phase. The project is structured for Python development with Flask web application components and Cloudflare Worker integration.

## Development Environment

- **Python Environment**: Uses virtual environment at `./venv/`
- **Python Interpreter**: `./venv/Scripts/python.exe` (Windows)
- **Code Formatting**: Black formatter (configured in VS Code settings)
- **Editor**: VS Code with Python extension configured

## Project Structure

```
├── src/
│   ├── config/     # Configuration modules
│   ├── services/   # Business logic and service layers
│   └── utils/      # Utility functions and helpers
├── tests/          # Test files (currently empty)
├── scripts/        # Automation and utility scripts (currently empty)
├── docs/           # Documentation (currently empty)
├── cloudflare-worker/  # Cloudflare Worker code (currently empty)
├── python-analyzer/    # Python analysis tools (currently empty)
└── venv/           # Python virtual environment
```

## Development Commands

Since this is a new project, standard Python commands apply:

### Environment Setup
```bash
# Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### Development
```bash
# Run Python scripts
python src/main.py

# Run tests (when implemented)
python -m pytest tests/

# Format code
black src/ tests/ scripts/
```

## Key Configuration Files

- `.env.example`: Template for environment variables (Sentry, JIRA, database connections)
- `requirements.txt`: Python dependencies (currently empty)
- `.gitignore`: Comprehensive ignore file covering Python, Flask, Node.js, Cloudflare Workers, and system files
- `.vscode/settings.json`: VS Code configuration with Python interpreter and formatting settings

## Expected Architecture Components

Based on the directory structure and .gitignore, this project is designed to handle:

1. **Flask Web Application**: Backend API service
2. **Sentry Integration**: Error monitoring and alerting automation
3. **JIRA Integration**: Issue tracking automation
4. **Cloudflare Workers**: Edge computing components
5. **Database Integration**: SQLite/PostgreSQL support
6. **Python Analysis Tools**: Custom tooling for code analysis

## Security Considerations

- Environment variables are properly gitignored
- Credentials and secrets are excluded from version control
- SSL certificates and API keys are protected in .gitignore
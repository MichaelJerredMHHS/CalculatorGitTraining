# Python GitHub Starter Project

This is a simple Python starter project for learning VS Code and GitHub integration.

## What is included

- `main.py` - simple command-line program
- `calculator.py` - reusable calculator functions
- `tests/test_calculator.py` - unit tests for the calculator functions
- `.gitignore` - ignores Python and editor temporary files

## Run locally

1. Open this folder in VS Code.
2. Create a virtual environment: `python -m venv .venv`
3. Activate it:
   - PowerShell: `.\.venv\Scripts\Activate.ps1`
4. Run the app:
   - `python main.py`
5. Run tests:
   - `python -m pytest`

## GitHub integration

1. Initialize Git locally: `git init`
2. Stage files: `git add .`
3. Commit: `git commit -m "Initial project setup"`
4. Create a GitHub repository and add it as a remote, for example:
   - `git remote add origin https://github.com/<your-username>/<repo-name>.git`
5. Push the code: `git push -u origin main`

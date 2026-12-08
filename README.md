# RepoCare AI

A free, open-source repository maintenance assistant. Version 0.1.0 includes a local repository checklist, CLI, Streamlit dashboard, read-only GitHub overview, issue-label suggestions, PR checklist, and release-note drafts.

**Honest scope:** Helpers are deterministic rules/templates, not LLM reasoning. No paid API key is required. The health score checks whether common files exist; it is not a code-quality or security certification.

## Install
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -e ".[app,dev]"
pytest -q
streamlit run dashboard/app.py
```

## CLI
```bash
repocare analyze .
repocare analyze . --json-out report.json
repocare github owner/repository
```

GitHub access is read-only. Public repositories work without a token; optional `GITHUB_TOKEN` raises API rate limits. Never commit credentials.

## Android
Use GitHub's mobile website editor or a cloud development environment such as Codespaces (subject to its current free allowance). Desktop is easier for local tests and the dashboard.

See `docs/INSTALLATION.md`, `docs/ARCHITECTURE.md`, and `CONTRIBUTING.md`.

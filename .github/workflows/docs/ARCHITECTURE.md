# Architecture
- `analyzer.py`: local filesystem checklist.
- `github_client.py`: read-only GitHub REST API client.
- `assistants.py`: deterministic triage and drafting helpers.
- `cli.py`: terminal commands.
- `dashboard/app.py`: Streamlit interface.

The initial release avoids paid model APIs and write permissions. Future LLM integrations should be opt-in, disclose data handling, and require human approval.

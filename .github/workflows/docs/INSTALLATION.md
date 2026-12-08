# Installation

## Windows PowerShell
```powershell
py -3.10 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[app,dev]"
pytest -q
streamlit run dashboard/app.py
```
If activation is blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal.

## macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[app,dev]"
pytest -q
streamlit run dashboard/app.py
```

Optional: copy `.env.example` to `.env` and set `GITHUB_TOKEN` for higher API limits. Do not commit `.env`.

# uv: one tool, a lock file, and a managed interpreter
uv init shiftboard && cd shiftboard
uv add requests
uv add --dev pytest
uv run pytest -q
# on a fresh clone:
uv sync

# pip + venv: the baseline every tool is compared with
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install requests pytest
pip freeze > requirements.txt
# on a fresh clone:
pip install -r requirements.txt
pip install uv

# The same clean-room exercise, cold caches on both sides for a fair race
pip cache purge && uv cache clean
time python3 -m venv .venv-pip
time .venv-pip/bin/pip install -q -r requirements.txt
time uv venv .venv-uv
time uv pip install -q --python .venv-uv -r requirements.txt

# One run in a cloud sandbox, installing requests and its 4 dependencies:
#                     pip + venv     uv
#   create env        2.8 s          0.10 s
#   install, cold     6.0 s          0.38 s
#   install, cached   0.8 s          0.11 s
# Your numbers will differ; the gap usually will not.

# uv's project workflow: no manual venv or requirements file
uv init demo && cd demo
uv add requests                  # edits pyproject.toml and writes uv.lock
uv run python -c "import requests; print(requests.__version__)"
uv sync                          # rebuild .venv exactly from uv.lock

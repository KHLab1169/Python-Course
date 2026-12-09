python3 -m venv .venv            # create an isolated environment
source .venv/bin/activate        # Windows: .venv\Scripts\activate
which python                     # now points inside .venv
pip install tabulate             # installs into .venv only
python -c "import tabulate; print(tabulate.__version__)"
deactivate                       # back to the system Python

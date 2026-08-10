# streamlit_app.py — Root-level entry point for Streamlit Cloud deployment
# Streamlit Cloud requires the main file to be in the repo root.
# We add the app/ directory to sys.path and then run app.py directly.

import sys, os

# Add the app/ folder to sys.path so map_utils and simulator are importable
APP_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app")
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
for _p in (ROOT_DIR, APP_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

# Execute the main app
exec(open(os.path.join(APP_DIR, "app.py"), encoding="utf-8").read())


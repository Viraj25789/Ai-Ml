"""Deployment entry point for Customer Churn Intelligence."""
import runpy
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent / "Customer Churn Intelligence"
APP_FILE = PROJECT_DIR / "app.py"

if not APP_FILE.is_file():
    raise FileNotFoundError(f"Original churn intelligence app was not found: {APP_FILE}")

sys.path.insert(0, str(PROJECT_DIR))
runpy.run_path(str(APP_FILE), run_name="__main__")

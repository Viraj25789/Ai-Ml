"""Run the original Ford prediction app from this deployment-safe folder."""
import runpy
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent / "Car Price Prediction"
APP_FILE = PROJECT_DIR / "app.py"

if not APP_FILE.is_file():
    raise FileNotFoundError(f"Original Ford app was not found: {APP_FILE}")

runpy.run_path(str(APP_FILE), run_name="__main__")

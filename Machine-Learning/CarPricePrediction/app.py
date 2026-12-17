"""Deployment entry point for the Ford Car Price Prediction demo.

The original project remains in its existing folder. This wrapper uses a
space-free deployment path so Streamlit can resolve its local requirements.txt.
"""
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent / "Car Price Prediction"
sys.path.insert(0, str(PROJECT_DIR))

import app  # noqa: E402,F401

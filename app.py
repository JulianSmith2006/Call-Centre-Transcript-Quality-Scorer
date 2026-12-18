```python
import json
import os
import re
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

APP_DIR = Path(__file__).parent

REQUIRED_COLUMNS = [
    "call_id",
    "agent_id",
    "call_date",
    "duration_sec",
    "transcript",
    "resolved"
]

CHECKLIST = [
    "greeting",
    "verification",
    "empathy",
    "resolution",
    "closing"
]

st.set_page_config(
    page_title="Call Centre Transcript Quality Scorer",
    page_icon="☎️",
    layout="wide"
)

# Load environment variables
load_dotenv(APP_DIR / ".env")


def get_api_key():
    """Read API key from Streamlit secrets or local .env."""

    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        key = ""

    return key or os.getenv("GROQ_API_KEY", "")


def mask_pii(text):
    """Mask common personal information."""

    text = str(text)

    text = re.sub(
        r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b",
        "[EMAIL MASKED]",
        text
    )

    text = re.sub(
        r"(?<!\d)(?:\+?\d[\d\s().-]{8,}\d)(?!\d)",
        "[PHONE/NUMBER MASKED]",
        text
    )

    text = re.sub(
        r"\b(?:\d[ -]*?){13,19}\b",
        "[CARD NUMBER MASKED]",
        text
    )

    text = re.sub(
        r"\b\d{1,5}\s+[\w\s.-]{2,30}\s(?:Street|St|Road|Rd|Avenue|Ave|Lane|Ln)\b",
        "[ADDRESS MASKED]",
        text,
        flags=re.I
    )

    return text


def load_prompt(filename, fallback):

    path = APP_DIR / "prompts" / filename

    if path.exists():
        return path.read_text(encoding="utf-8")

    return fallback


def extract_json(content):

    content = content.strip()

    content = re.sub(r"^```(?:json)?\s*", "", content)
   
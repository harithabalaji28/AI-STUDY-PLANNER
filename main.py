
import streamlit as st
from datetime import datetime, date, timedelta
import json
import os
import time
import pandas as pd

# ==================================================
# AI STUDY PLANNER
# ==================================================

st.set_page_config(
    page_title="AI Study Planner",
    page_icon="📚",
    layout="wide"
)

HISTORY_FILE = "study_history.json"
TIMER_FILE = "timer_history.json"


# ==================================================
# FILE FUNCTIONS
# ==================================================

def load_json(filename):
    if os.path.exists(filename):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)

                if isinstance(data, list):
                    return data

                return []

        except (json.JSONDecodeError, OSError):
            return []

    return []


def save_json(filename, data):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

    except OSError as error:
        st.error(f"Unable to save file: {error}")


def format_timer(seconds):
    seconds = max(0, int(seconds or 0))

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60

    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def calculate_study_streak(history):

    study_dates = set()

    for item in history:

        try:

            if int(item.get("seconds", 0)) > 0:

                study_dates.add(
                    datetime.strptime(
                        item["date"],
                        "%Y-%m-%d"
                    ).date()
                )

        except (ValueError, TypeError, KeyError):
            pass

    if not study_dates:
        return 0

    today = date.today()

    current_date = (
        today
        if today in study_dates
        else today - timedelta(days=1)
    )

import json
import os
import re
from datetime import datetime

STATE_FILE = "state.json"


# ---------- 1. Load already processed email IDs ----------
def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    return []


# ---------- 2. Save new processed IDs ----------
def save_state(ids):
    with open(STATE_FILE, "w") as f:
        json.dump(ids, f)


# ---------- 3. Clean email text ----------
def clean_text(text):

    # Remove invisible characters
    text = re.sub(r"[^\x00-\x7F]+", " ", text)

    # Fix common HTML symbols
    text = text.replace("&#39;", "'")
    text = text.replace("&amp;", "&")

    return text.strip()


# ---------- 4. Format date ----------
def format_date(date_str):
    try:
        d = datetime.strptime(date_str[:25], "%a, %d %b %Y %H:%M:%S")
        return d.strftime("%d-%m-%Y %I:%M %p")
    except:
        return date_str


# ---------- 5. Remove duplicate emails ----------
def filter_new_emails(emails):

    old_ids = load_state()

    new_emails = []

    for e in emails:
        if e["id"] not in old_ids:
            # Clean data
            e["content"] = clean_text(e["content"])
            e["date"] = format_date(e["date"])

            new_emails.append(e)

    # Save updated IDs
    all_ids = old_ids + [e["id"] for e in new_emails]
    save_state(all_ids)

    return new_emails

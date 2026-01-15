from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config import SPREADSHEETID, RANGENAME


SPREADSHEET_ID = SPREADSHEETID
RANGE = RANGENAME

def append_to_sheet(emails):

    creds = Credentials.from_authorized_user_file("token.json")

    service = build("sheets", "v4", credentials=creds)

    values = []

    for email in emails:
        values.append([
            email["from"],
            email["subject"],
            email["date"],
            email["content"]
        ])

    body = {
        "values": values
    }

    service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range=RANGE,
        valueInputOption="RAW",
        insertDataOption="INSERT_ROWS",
        body=body
    ).execute()


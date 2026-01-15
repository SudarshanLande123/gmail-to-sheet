from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os
from datetime import datetime


SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.modify",
    "https://www.googleapis.com/auth/spreadsheets"
]


def authenticate_gmail():
    creds = None

    # Check if token already exists
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    # If no valid credentials, login
    if not creds:
        flow = InstalledAppFlow.from_client_secrets_file(
            "credentials/credentials.json", SCOPES
        )

        creds = flow.run_local_server(port=0)

        # Save token
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    service = build("gmail", "v1", credentials=creds)
    return service


def get_unread_emails(service):
    email_list = []

    # Fetch only 10 unread emails
    results = service.users().messages().list(
        userId="me",
        labelIds=["INBOX"],
        q="is:unread",
        maxResults=10
    ).execute()

    messages = results.get("messages", [])
    print(f"Total fetched messages: {len(messages)}")

    for i, msg in enumerate(messages, start=1):
        # Fetch metadata only, not full email
        msg_data = service.users().messages().get(
            userId="me",
            id=msg["id"],
            format="metadata",
            metadataHeaders=["From", "Subject", "Date"]
        ).execute()

        headers = msg_data["payload"]["headers"]
        subject = sender = date = ""
        for h in headers:
            if h["name"] == "Subject":
                subject = h["value"]
            if h["name"] == "From":
                sender = h["value"]
            if h["name"] == "Date":
                date = h["value"]

        snippet = msg_data.get("snippet", "")

        email_list.append({
            "id": msg["id"],
            "from": sender,
            "subject": subject,
            "date": date,
            "content": snippet
        })


    return email_list




def mark_as_read(service, msg_id):
    service.users().messages().modify(
        userId="me",
        id=msg_id,
        body={"removeLabelIds": ["UNREAD"]}
    ).execute()




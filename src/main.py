from gmail_service import authenticate_gmail, get_unread_emails
from sheets_service import append_to_sheet
from gmail_service import mark_as_read


# 1. Connect Gmail
service = authenticate_gmail()

print("Gmail connected successfully!")

# 2. Get unread emails
emails = get_unread_emails(service)

print("Total UNREAD emails:", len(emails))

if emails:

    # 3. Save to Google Sheet
    append_to_sheet(emails)

    print("Emails added to Google Sheet!")

    # 4. Mark them as read
    for email in emails:
        mark_as_read(service, email["id"])

    print("Marked emails as READ")

else:
    print("No unread emails to save.")


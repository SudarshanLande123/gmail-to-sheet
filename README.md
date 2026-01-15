# Gmail to Google Sheets Automation

## 📌 Project Overview
This project reads unread emails from Gmail and logs them into Google Sheets using OAuth 2.0 authentication.

### Data Stored in Sheet
| Column | Description |
|------|-------------|
| From | Sender email |
| Subject | Email subject |
| Date | Received time |
| Content | Plain text body |

---

## 🧱 Architecture

Gmail API → Python Script → Parser → Google Sheets API

1. OAuth login
2. Fetch unread mails
3. Parse fields
4. Save to Sheet
5. Mark as read
6. Store state

---

## 🔁 State Persistence

### How duplicates are prevented
- Every processed email ID is stored in `state.json`
- On next run:
  - IDs are checked
  - Only NEW emails are saved

### Why this method
- Faster than checking Google Sheet each time  
- Works offline  
- No extra API cost

---

## 🔐 OAuth Flow

1. User login via Google  
2. Consent screen  
3. token.json generated  
4. Token reused next time

---

## ▶ How to Run

```bash
pip install -r requirements.txt
python src/main.py
```

---

## 🧪 Challenges Faced

1. Gmail limit 20 →   
2. Scope error → regenerated token  
3. Duplicate entries → state.json solution

---

## ⚠ Limitations

- Reads only plain text  
- Large inbox takes time  
- Requires manual OAuth first time

---

## Author
Your Name: Sudarshan Lande

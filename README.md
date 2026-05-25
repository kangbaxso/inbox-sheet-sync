# Inbox Sheet Sync

A lightweight Gmail-to-Google-Sheets pipeline skeleton. It extracts email metadata, normalizes it, and appends rows to a Google Sheet.

## Use cases
- Lead inbox tracking
- Support mailbox triage
- Campaign reply logging
- Airdrop allowlist email monitoring

## Quick start
```bash
pip install -r requirements.txt
python inbox_sheet_sync.py examples/sample_emails.json
```

The sample mode prints normalized rows. Wire it to Google APIs by setting `GOOGLE_APPLICATION_CREDENTIALS` or OAuth token handling in your environment.

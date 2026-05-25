#!/usr/bin/env python3
import json, sys, datetime
from pathlib import Path

def parse_date(value):
    if not value:
        return ''
    value = value.replace('Z', '+00:00')
    try:
        return datetime.datetime.fromisoformat(value).date().isoformat()
    except ValueError:
        return value[:10]

def normalize(email):
    return {
        'date': parse_date(email.get('date')),
        'from': email.get('from',''),
        'subject': email.get('subject','').strip(),
        'snippet': email.get('snippet','')[:140],
        'label': classify(email),
    }
def classify(email):
    s=(email.get('subject','')+' '+email.get('snippet','')).lower()
    if any(w in s for w in ['invoice','payment','receipt']): return 'finance'
    if any(w in s for w in ['airdrop','allowlist','quest']): return 'web3'
    if any(w in s for w in ['meeting','calendar','schedule']): return 'calendar'
    return 'general'
def main():
    if len(sys.argv)<2: print('usage: inbox_sheet_sync.py sample_emails.json'); return 2
    rows=[normalize(x) for x in json.loads(Path(sys.argv[1]).read_text())]
    print(json.dumps(rows, indent=2))
if __name__=='__main__': raise SystemExit(main() or 0)

# Email Header Analyzer

This tool reads a raw email header and flags any signs of phishing. It traces the path it took,
checks the sender authentication, and even made it print in color-coded results so it is easier
to see at a glance. 

![Phishing](screenshots/phishing-flag.png)

## What it Does
- Pulls key header fields
- Traces the sender path
- Reads Sender Policy Framework (SPF)
- Reads DomainKeys Identified Mail (DKIM)
- Reads Domain-based Message Authentication, Reporting and Conformance (DMARC)
- Runs 5 red-flag checks
    - Return-Path mismatch
    - Reply-To mismatch
    - Message-ID domain mismatch
    - Failed authentication
    - Pressure/urgency words (added filter for "act now", "verify immediately", "account suspended")
- Prints verdicts color-coded.

## Install
```
git clone https://github.com/ItsTeryn/email-header-analyzer.git
cd email-header-analyzer
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage
```
python main.py samples/sample1.txt
    - This one will show a flagged example.

python main.py samples/clean.txt
    - This one will show a clean verdict.
```

## Example Output
Phishing, flagged: 
![Phishing](screenshots/phishing-flag.png)

Clean, passes
![Clean](screenshots/clean-flag.png)

## Known Limits
Spam is not phishing. Real marketed emails can trip flags. 
IPv6 hops shown as (unknown). 

## Roadmap
- [ ] Risk Scores
- [ ] Lookalike-domain checks
- [ ] Attachment hashing
- [ ] JSON output for SIEM integration

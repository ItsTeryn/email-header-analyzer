# Email Header Analyzer

This tool reads a raw email header and flags any signs of phishing. It traces the path it took,
checks the sender authentication, and prints in color-coded results so it is easier
to see at a glance. 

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
    - Pressure/urgency words (added filter for "urgent", "locked", "verify")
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
Run the phishing sample to see a flagged result:
```
python main.py samples/sample1.txt
```
Run the clean sample to see a clean result:
```
python main.py samples/clean.txt
    - This one will show a clean verdict.
```
If on Windows (using GitBash) use 'python' instead of 'python3'.

## Example Output
Phishing, flagged: 
![Phishing](screenshots/phishing-flag.png)

Clean, passes
![Clean](screenshots/clean-flag.png)

## Known Limits
- Spam is not phishing
    I used real marketing email from my personal mailbox that came from my spam folder. It passed SPF, DKIM, and DMARC, but still got flagged. Causes that I found: sibiling domains. Companies that have more than one domain.
- All flags count the same, weighted risk scoring will fix this (WIP)
- Does not check DNS yet, just reads the provider's results. (WIP)       

## Roadmap
- [ ] Risk Scores
- [ ] Lookalike-domain checks
- [ ] Attachment hashing
- [ ] JSON output for SIEM integration

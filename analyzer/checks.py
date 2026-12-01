from email.utils import parseaddr

URGENT_WORDS = [
    "urgent",
    "locked",
    "suspended",
    "verify",
    "immediately",
    "password",
    "unusual activity",
]


def get_domain(value):
    """Pull the domain out of an address.

    Example: 'Bank <alerts@bank.com>' becomes 'bank.com'.
    """
    _, address = parseaddr(str(value))
    if "@" not in address:
        return ""
    return address.split("@")[-1].lower().strip()


def same_org(domain_a, domain_b):
    """True if two domains match, or one is a subdomain.

    Example: 'mail.bank.com' and 'bank.com' count as the same.
    """
    return (
        domain_a == domain_b
        or domain_a.endswith("." + domain_b)
        or domain_b.endswith("." + domain_a)
    )


def find_red_flags(msg, auth_results):
    """Look for common phishing signs.

    Returns a list of plain-English warnings.
    """
    flags = []

    from_domain = get_domain(msg.get("From", ""))
    return_domain = get_domain(msg.get("Return-Path", ""))
    reply_domain = get_domain(msg.get("Reply-To", ""))
    msgid_domain = get_domain(msg.get("Message-ID", ""))

    # Check 1: where do bounced emails go?
    if from_domain and return_domain:
        if not same_org(from_domain, return_domain):
            flags.append(
                f"Return-Path domain ({return_domain}) does not "
                f"match From domain ({from_domain}). "
                "Bounces go somewhere other than the claimed "
                "sender."
            )

    # Check 2: who gets my reply?
    if from_domain and reply_domain:
        if not same_org(from_domain, reply_domain):
            flags.append(
                f"Reply-To domain ({reply_domain}) does not "
                f"match From domain ({from_domain}). "
                "Replies would go to someone else."
            )

    # Check 3: which server stamped this email?
    if from_domain and msgid_domain:
        if not same_org(from_domain, msgid_domain):
            flags.append(
                f"Message-ID domain ({msgid_domain}) does not "
                f"match From domain ({from_domain}). "
                "The sending server may not belong to the "
                "claimed sender."
            )

    # Check 4: did it pass SPF, DKIM, and DMARC?
    for check, result in auth_results.items():
        if result != "pass":
            flags.append(
                f"{check.upper()} result is '{result}'. "
                "The email did not pass this check."
            )

    # Check 5: is the subject trying to rush me?
    subject = str(msg.get("Subject", "")).lower()
    found_words = [
        word for word in URGENT_WORDS if word in subject
    ]
    if found_words:
        flags.append(
            f"Subject uses pressure words "
            f"({', '.join(found_words)}). "
            "Phishing often tries to rush you."
        )

    return flags

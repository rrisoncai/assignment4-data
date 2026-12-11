"""Problem (mask_pii): mask emails, phone numbers, and IPv4 addresses."""

import re


def mask_emails(text: str) -> tuple[str, int]:
    pattern = r"(?<![\w.+-])[a-zA-Z0-9]+(?:[._%+-][a-zA-Z0-9]+)*@(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}(?![\w-])"
    return re.subn(pattern, "|||EMAIL_ADDRESS|||", text)

def mask_phone_numbers(text: str) -> tuple[str, int]:
    pattern = r"(?<!\w)(?:\([0-9]{3}\)|[0-9]{3})[ -]?[0-9]{3}[ -]?[0-9]{4}(?!\w)"
    return re.subn(pattern, "|||PHONE_NUMBER|||", text)


def mask_ips(text: str) -> tuple[str, int]:
    octet = r"(?:25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])"
    pattern = rf"(?<![\w.]){octet}(?:\.{octet}){{3}}(?!\w|\.[0-9])"
    return re.subn(pattern, "|||IP_ADDRESS|||", text)

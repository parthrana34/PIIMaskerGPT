"""Regex and heuristic patterns used for PII detection."""
from __future__ import annotations

import regex

STATE_ABBR = (
    "AL|AK|AZ|AR|CA|CO|CT|DE|FL|GA|HI|ID|IL|IN|IA|KS|KY|LA|ME|MD|MA|MI|MN|MS|MO|MT|NE|NV|NH|NJ|NM|NY|NC|ND|OH|OK|OR|PA|RI|SC|SD|TN|TX|UT|VT|VA|WA|WV|WI|WY"
)
STREET_SUFFIX = (
    r"Street|St|Road|Rd|Avenue|Ave|Boulevard|Blvd|Lane|Ln|Court|Ct|Drive|Dr|Terrace|Ter|Place|Pl|Circle|Cir|Way|Trail|Pkwy|Parkway|Square|Sq"
)
UNIT_PATTERN = r"(?:\s*(?:Apt|Apartment|Suite|Ste|Unit)\.?\s*[A-Za-z0-9-]+)?"
CITY_NAME = r"[A-Za-z][A-Za-z\.\- ]{1,40}?"
ZIP_PATTERN = r"\d{5}(?:-\d{4})?"

FULL_ADDRESS_PATTERN = regex.compile(
    rf"\b\d{{1,5}}\s+(?:[A-Za-z0-9]+(?:[-']?[A-Za-z0-9]+)?\s+){1,6}(?:{STREET_SUFFIX})\b{UNIT_PATTERN}(?:\s*,?\s*{CITY_NAME}\s*,\s*(?:{STATE_ABBR})\s+{ZIP_PATTERN})?",
    regex.IGNORECASE,
)

STREET_PATTERN = regex.compile(
    rf"\b\d{{1,5}}\s+(?:[A-Za-z0-9]+(?:[-']?[A-Za-z0-9]+)?\s+){1,6}(?:{STREET_SUFFIX})\b{UNIT_PATTERN}",
    regex.IGNORECASE,
)

EMAIL_PATTERN = regex.compile(
    r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b",
    regex.IGNORECASE,
)

PHONE_PATTERN = regex.compile(
    r"\b(?:\+1[\s-.]*)?(?:\(\d{3}\)|\d{3})[\s-.]?\d{3}[\s-.]?\d{4}\b",
    regex.IGNORECASE,
)

ZIP_ONLY_PATTERN = regex.compile(rf"\b{ZIP_PATTERN}\b")

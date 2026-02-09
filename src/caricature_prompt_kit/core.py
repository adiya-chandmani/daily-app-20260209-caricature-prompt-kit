from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable

PII_PATTERNS: list[tuple[str, re.Pattern[str], str]] = [
    (
        "email",
        re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE),
        "Remove or mask email addresses.",
    ),
    (
        "phone",
        re.compile(
            r"(?:(?:\+?\d{1,3}[\s-]?)?(?:\(\d{2,4}\)|\d{2,4})[\s-]?)?\d{3,4}[\s-]?\d{4}\b"
        ),
        "Remove or mask phone numbers.",
    ),
    (
        "address",
        re.compile(
            r"\b\d{1,5}\s+\w+(?:\s+\w+){0,4}\s+(?:St|Street|Ave|Avenue|Rd|Road|Blvd|Boulevard|Ln|Lane|Dr|Drive)\b",
            re.IGNORECASE,
        ),
        "Avoid street addresses.",
    ),
    (
        "ssn_like",
        re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
        "Avoid national ID / SSN-like numbers.",
    ),
]


@dataclass(frozen=True)
class PiiFinding:
    kind: str
    match: str
    advice: str


def find_pii(text: str) -> list[PiiFinding]:
    findings: list[PiiFinding] = []
    for kind, pat, advice in PII_PATTERNS:
        for m in pat.finditer(text):
            findings.append(PiiFinding(kind=kind, match=m.group(0), advice=advice))
    uniq: dict[tuple[str, str], PiiFinding] = {}
    for f in findings:
        uniq[(f.kind, f.match)] = f
    return list(uniq.values())


def mask_pii(text: str, findings: Iterable[PiiFinding]) -> str:
    out = text
    for f in sorted(findings, key=lambda x: len(x.match), reverse=True):
        out = out.replace(f.match, "[REDACTED]")
    return out


def build_prompt(*, persona: str, job: str, vibes: str, style: str, extras: str = "") -> str:
    """Build a shareable prompt for the viral 'AI caricature' trend.

    This intentionally does NOT call any model API. It only outputs a prompt.
    """

    base = (
        "Create a humorous but respectful cartoon caricature of me and my job. "
        "Use a clean, high-contrast style that reads well as a profile picture. "
        "Keep it flattering (no insults), and avoid adding any real-world identifying details.\n\n"
        f"About me (persona): {persona}\n"
        f"My job: {job}\n"
        f"Vibes/quirks: {vibes}\n"
        f"Art style: {style}\n"
    )

    if extras.strip():
        base += f"Extra notes: {extras.strip()}\n"

    base += (
        "\nOutput: 1 image.\n"
        "Constraints: no logos, no exact company names, no addresses, no phone numbers, "
        "no email, no private info."
    )
    return base


def to_prompt_card_md(prompt: str) -> str:
    return (
        "# Caricature Prompt Card\n\n"
        "Copy/paste this into your favorite image model (or ChatGPT image)\n\n"
        "```\n"
        f"{prompt.strip()}\n"
        "```\n"
    )

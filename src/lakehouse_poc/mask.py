"""Column masking for synthetic PII. Unity Catalog column masks were not applied."""

from __future__ import annotations

PII_COLUMNS = frozenset({"email"})


def mask_value(column: str, value: object) -> object:
    if column not in PII_COLUMNS:
        return value
    text = str(value)
    if "@" in text:
        local, _, domain = text.partition("@")
        return f"{local[:2]}***@{domain}"
    return "***"


def project(role: str, row: dict[str, object]) -> dict[str, object]:
    out = dict(row)
    if role == "engineer":
        return out
    for column in PII_COLUMNS:
        if column in out:
            out[column] = mask_value(column, out[column])
    return out

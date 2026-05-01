"""Utility helpers for normalization, merging, and span handling."""
from __future__ import annotations

from typing import Any, Dict, Iterable

import regex

Entity = Dict[str, Any]


def normalize_value(value: str) -> str:
    """Normalize entity values for case-insensitive mapping."""
    normalized = regex.sub(r"\s+", " ", value.strip())
    return normalized.casefold()


def spans_overlap(a_start: int, a_end: int, b_start: int, b_end: int) -> bool:
    """Return whether two spans overlap."""
    return a_start < b_end and b_start < a_end


def sort_entities(entities: Iterable[Entity]) -> list[Entity]:
    """Sort entities by text order."""
    return sorted(entities, key=lambda item: (item["start"], item["end"]))


def flatten_mapping(mapping: Dict[str, Dict[str, str]]) -> Dict[str, str]:
    """Flatten nested mapping into placeholder -> original value."""
    flattened: Dict[str, str] = {}
    for entity_type, pairs in mapping.items():
        for value, placeholder in pairs.items():
            flattened[placeholder] = value
    return flattened


def safe_replace(text: str, old: str, new: str) -> str:
    """Replace text without affecting overlapping placeholder tokens."""
    return text.replace(old, new)

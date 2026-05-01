"""Detect PII entities using spaCy and regex heuristics."""
from __future__ import annotations

from typing import Any, Dict, List

from .models.spacy_loader import get_nlp
from .patterns import (
    EMAIL_PATTERN,
    FULL_ADDRESS_PATTERN,
    PHONE_PATTERN,
    STREET_PATTERN,
    ZIP_ONLY_PATTERN,
)
from .utils import sort_entities, spans_overlap

Entity = Dict[str, Any]

PRIORITY = {
    "ADDRESS": 1,
    "EMAIL": 2,
    "PHONE": 2,
    "PERSON": 3,
}


def _create_entity(entity_type: str, value: str, start: int, end: int) -> Entity:
    return {
        "type": entity_type,
        "value": value.strip(),
        "start": start,
        "end": end,
    }


def _extract_spacy_persons(text: str) -> List[Entity]:
    nlp = get_nlp()
    doc = nlp(text)
    persons: List[Entity] = []
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            persons.append(_create_entity("PERSON", ent.text, ent.start_char, ent.end_char))
    return persons


def _extract_spacy_locations(text: str) -> List[tuple[int, int, str]]:
    nlp = get_nlp()
    doc = nlp(text)
    locations: List[tuple[int, int, str]] = []
    for ent in doc.ents:
        if ent.label_ in {"GPE", "LOC"}:
            locations.append((ent.start_char, ent.end_char, ent.text))
    return locations


def _find_address_extension(text: str, start: int, end: int) -> int:
    tail = text[end : end + 120]
    extension_pattern = r"^\s*,?\s*[A-Za-z][A-Za-z\.\- ]{1,40}?\s*,\s*[A-Z]{2}\s+\d{5}(?:-\d{4})?"
    match = __import__("regex").match(extension_pattern, tail, regex.IGNORECASE)
    if match:
        return end + match.end()
    return end


def _extract_addresses(text: str) -> List[Entity]:
    addresses: List[Entity] = []
    seen_ranges: List[tuple[int, int]] = []
    location_spans = _extract_spacy_locations(text)

    for match in FULL_ADDRESS_PATTERN.finditer(text):
        start, end = match.span()
        addresses.append(_create_entity("ADDRESS", match.group(), start, end))
        seen_ranges.append((start, end))

    for match in STREET_PATTERN.finditer(text):
        start, end = match.span()
        if any(spans_overlap(start, end, existing_start, existing_end) for existing_start, existing_end in seen_ranges):
            continue
        extended_end = _find_address_extension(text, start, end)
        for location_start, location_end, _ in location_spans:
            if 0 <= location_start - end <= 5:
                extended_end = max(extended_end, location_end)
                break
        addresses.append(_create_entity("ADDRESS", text[start:extended_end], start, extended_end))
        seen_ranges.append((start, extended_end))

    return addresses


def _extract_regex_entities(text: str) -> List[Entity]:
    entities: List[Entity] = []
    for match in EMAIL_PATTERN.finditer(text):
        entities.append(_create_entity("EMAIL", match.group(), match.start(), match.end()))
    for match in PHONE_PATTERN.finditer(text):
        entities.append(_create_entity("PHONE", match.group(), match.start(), match.end()))
    for match in ZIP_ONLY_PATTERN.finditer(text):
        entities.append(_create_entity("ADDRESS", match.group(), match.start(), match.end()))
    return entities


def _resolve_conflicts(entities: List[Entity]) -> List[Entity]:
    sorted_entities = sorted(
        entities,
        key=lambda item: (
            PRIORITY.get(item["type"], 99),
            -(item["end"] - item["start"]),
            item["start"],
        ),
    )
    accepted: List[Entity] = []
    for candidate in sorted_entities:
        conflict = False
        for accepted_entity in accepted:
            if spans_overlap(candidate["start"], candidate["end"], accepted_entity["start"], accepted_entity["end"]):
                conflict = True
                break
        if not conflict:
            accepted.append(candidate)
    return sorted(accepted, key=lambda item: item["start"])


def detect_entities(text: str) -> List[Entity]:
    """Return a list of detected PII entities in the text."""
    persons = _extract_spacy_persons(text)
    addresses = _extract_addresses(text)
    regex_entities = _extract_regex_entities(text)

    all_entities = persons + addresses + regex_entities
    unique_entities: List[Entity] = []
    seen_spans: set[tuple[int, int, str]] = set()
    for entity in all_entities:
        key = (entity["start"], entity["end"], entity["type"])
        if key not in seen_spans:
            unique_entities.append(entity)
            seen_spans.add(key)

    resolved_entities = _resolve_conflicts(unique_entities)
    return sort_entities(resolved_entities)

"""Build mapping structures and apply masking/unmasking replacements."""
from __future__ import annotations

from typing import Any, Dict, List

from .utils import flatten_mapping, normalize_value, safe_replace

Entity = Dict[str, Any]


def build_mapping(entities: List[Entity]) -> Dict[str, Dict[str, str]]:
    """Build a consistent mapping of PII values to placeholders."""
    mapping: Dict[str, Dict[str, str]] = {}
    seen: Dict[str, Dict[str, str]] = {}
    counters: Dict[str, int] = {}

    for entity in entities:
        entity_type = entity["type"]
        value = entity["value"].strip()
        normalized_value = normalize_value(value)

        if entity_type not in mapping:
            mapping[entity_type] = {}
            seen[entity_type] = {}
            counters[entity_type] = 0

        if normalized_value in seen[entity_type]:
            continue

        counters[entity_type] += 1
        placeholder = f"{entity_type}{counters[entity_type]}"
        mapping[entity_type][value] = placeholder
        seen[entity_type][normalized_value] = placeholder

    return mapping


def replace_entities(text: str, entities: List[Entity], mapping: Dict[str, Dict[str, str]]) -> str:
    """Replace detected PII spans with consistent placeholders."""
    placeholder_lookup: Dict[str, Dict[str, str]] = {}
    for entity_type, pairs in mapping.items():
        placeholder_lookup[entity_type] = {
            normalize_value(value): placeholder for value, placeholder in pairs.items()
        }

    masked_text = text
    for entity in sorted(entities, key=lambda item: item["start"], reverse=True):
        entity_type = entity["type"]
        value = entity["value"].strip()
        normalized_value = normalize_value(value)
        placeholder = placeholder_lookup.get(entity_type, {}).get(normalized_value)
        if not placeholder:
            continue
        placeholder_token = f"[{placeholder}]"
        masked_text = masked_text[: entity["start"]] + placeholder_token + masked_text[entity["end"] :]

    return masked_text


def unmask_text(masked_text: str, mapping: Dict[str, Dict[str, str]]) -> str:
    """Restore original values from the placeholder mapping."""
    reverse_map: Dict[str, str] = flatten_mapping(mapping)
    sorted_placeholders = sorted(reverse_map.items(), key=lambda item: -len(item[0]))
    unmasked_text = masked_text
    for placeholder, original in sorted_placeholders:
        token = f"[{placeholder}]"
        unmasked_text = safe_replace(unmasked_text, token, original)
    return unmasked_text

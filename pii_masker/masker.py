"""Public masking API for pii-masker-gpt."""
from __future__ import annotations

import argparse
import json
from typing import Any, Dict, List

from .detector import detect_entities
from .replacer import build_mapping, replace_entities, unmask_text


def mask(text: str) -> Dict[str, Any]:
    """Mask PII in a single text string."""
    entities = detect_entities(text)
    mapping = build_mapping(entities)
    masked_text = replace_entities(text, entities, mapping)
    return {
        "masked_text": masked_text,
        "mapping": mapping,
        "entities": entities,
    }


def batch_mask(texts: List[str]) -> List[Dict[str, Any]]:
    """Mask a list of strings in batch."""
    return [mask(text) for text in texts]


def unmask(masked_text: str, mapping: Dict[str, Dict[str, str]]) -> str:
    """Restore original PII values from a masked text and mapping."""
    return unmask_text(masked_text, mapping)


def main() -> None:
    """Command-line entry point for masking text."""
    parser = argparse.ArgumentParser(description="Mask PII in a text prompt.")
    parser.add_argument("text", nargs="+", help="Text to mask.")
    parser.add_argument(
        "--show-mapping",
        action="store_true",
        help="Print the mapping JSON object after masking.",
    )
    args = parser.parse_args()
    full_text = " ".join(args.text)
    result = mask(full_text)

    print(result["masked_text"])
    if args.show_mapping:
        print(json.dumps(result["mapping"], indent=2))
    else:
        print(json.dumps(result["mapping"], indent=2))

"""Load the spaCy model once and reuse it across the package."""
from __future__ import annotations

from typing import Optional

import spacy
from spacy.language import Language

_NLP: Optional[Language] = None


def get_nlp() -> Language:
    """Load and cache the spaCy en_core_web_sm model."""
    global _NLP
    if _NLP is None:
        try:
            _NLP = spacy.load("en_core_web_sm")
        except OSError as exc:
            raise RuntimeError(
                "SpaCy model 'en_core_web_sm' is not installed. "
                "Install it with: python -m spacy download en_core_web_sm"
            ) from exc
    return _NLP

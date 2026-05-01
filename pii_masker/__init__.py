"""PII Masker GPT public API."""
from __future__ import annotations

from .masker import batch_mask, mask, unmask

__all__ = ["mask", "unmask", "batch_mask"]


def main() -> None:
    """CLI entry point for pii-masker."""
    from .masker import main as _main

    _main()

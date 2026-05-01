from pii_masker import mask, unmask


def test_unmasking_restores_original_text() -> None:
    text = "John lives at 123 Main St, Boston, MA 02118 and contacts john@example.com."
    result = mask(text)
    unmasked = unmask(result["masked_text"], result["mapping"])

    assert unmasked == text


def test_unmasking_handles_repeated_placeholders() -> None:
    text = "Jane used jane@example.com. Jane later emailed jane@example.com again."
    result = mask(text)
    unmasked = unmask(result["masked_text"], result["mapping"])

    assert unmasked == text


def test_unmasking_keeps_formatting() -> None:
    text = "Call Mike at (212) 555-0123 or at (212) 555-0123."
    result = mask(text)
    unmasked = unmask(result["masked_text"], result["mapping"])

    assert unmasked == text

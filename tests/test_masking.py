from pii_masker import mask


def test_masking_multiple_same_entities() -> None:
    text = "John met john at 123 Main St. John then left."
    result = mask(text)

    assert "[PERSON1] met [PERSON1] at [ADDRESS1]. [PERSON1] then left." in result["masked_text"]
    assert result["mapping"]["PERSON"]
    assert list(result["mapping"]["PERSON"].values()) == ["PERSON1"]
    assert result["mapping"]["ADDRESS"]


def test_masking_mixed_pii_types() -> None:
    text = (
        "Alice lives at 500 Elm Rd, Springfield, IL 62704. "
        "Her email is alice@example.com and her phone is 217-555-0198."
    )
    result = mask(text)

    assert "[PERSON1] lives at [ADDRESS1]." in result["masked_text"]
    assert "[EMAIL1]" in result["masked_text"]
    assert "[PHONE1]" in result["masked_text"]
    assert result["mapping"]["PERSON"]["Alice"] == "PERSON1"
    assert result["mapping"]["EMAIL"]["alice@example.com"] == "EMAIL1"
    assert result["mapping"]["PHONE"]["217-555-0198"] == "PHONE1"


def test_address_detection_combines_city_state_zip() -> None:
    text = "Bob moved to 742 Evergreen Terrace, Springfield, IL 62704 last year."
    result = mask(text)

    assert "[ADDRESS1]" in result["masked_text"]
    assert result["mapping"]["ADDRESS"]
    masked_value = list(result["mapping"]["ADDRESS"].keys())[0]
    assert "742 Evergreen Terrace" in masked_value
    assert "Springfield" in masked_value
    assert "62704" in masked_value


def test_masking_preserves_order_and_counts() -> None:
    text = "John and Mary both live at 123 Main St and 123 Main St is their address."
    result = mask(text)

    assert result["masked_text"].count("[ADDRESS1]") == 2
    assert "123 Main St" in list(result["mapping"]["ADDRESS"].keys())[0]
    assert result["mapping"]["ADDRESS"]

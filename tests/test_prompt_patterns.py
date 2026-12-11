import pytest

from src.prompt_patterns import (
    classification_prompt,
    extraction_prompt,
    summary_prompt,
)


def test_extraction_prompt_includes_fields_and_text():
    prompt = extraction_prompt("Paid $15 on Monday", fields="amount, date")
    assert "amount, date" in prompt
    assert "Paid $15 on Monday" in prompt
    assert "valid JSON" in prompt


def test_classification_prompt_contains_labels_and_message():
    prompt = classification_prompt("A crash on startup")
    assert "bug, feature, or other" in prompt
    assert "A crash on startup" in prompt


def test_summary_prompt_requires_grounding():
    assert "Use only information supported" in summary_prompt("Source text")


def test_missing_template_value_is_reported():
    from src.prompt_patterns import _render, _EXTRACTION

    with pytest.raises(ValueError, match="Missing required prompt values"):
        _render(_EXTRACTION, text="Example")

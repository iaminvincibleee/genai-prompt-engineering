"""Model-independent prompt templates and input validation."""

from string import Template

_EXTRACTION = Template(
    """Extract the requested fields from the text. Return valid JSON only.
If a value is absent, use null. Do not infer facts not present in the text.
Fields: $fields
Text: $text"""
)
_CLASSIFICATION = Template(
    """Classify the message as one of: $labels.
Use the examples as guidance, then return only the best matching label.
Examples:
$examples
Message: $message
Label:"""
)
_SUMMARY = Template(
    """Summarize the source for $audience in at most $max_words words.
Use only information supported by the source. If a key fact is missing, say so.
Source:
$source"""
)


def _render(template: Template, **values: str) -> str:
    missing = [key for key in template.get_identifiers() if key not in values]
    if missing:
        raise ValueError(f"Missing required prompt values: {', '.join(missing)}")
    return template.substitute(values)


def extraction_prompt(text: str, fields: str = "name, date, and amount") -> str:
    return _render(_EXTRACTION, text=text, fields=fields)


def classification_prompt(message: str) -> str:
    examples = "- 'The app crashes on launch' -> bug\n- 'Please add dark mode' -> feature"
    return _render(
        _CLASSIFICATION,
        labels="bug, feature, or other",
        examples=examples,
        message=message,
    )


def summary_prompt(source: str, audience: str = "a busy team lead", max_words: str = "80") -> str:
    return _render(_SUMMARY, audience=audience, max_words=max_words, source=source)

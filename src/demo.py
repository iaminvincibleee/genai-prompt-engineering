from .prompt_patterns import classification_prompt, extraction_prompt, summary_prompt


def main() -> None:
    print("=== Structured extraction ===")
    print(extraction_prompt("Invoice 1042 dated 2026-03-01 totals $89.50."))
    print("\n=== Few-shot classification ===")
    print(classification_prompt("The export button fails for large files."))
    print("\n=== Grounded summary ===")
    print(summary_prompt("The release moves to Friday because the integration test is still failing."))


if __name__ == "__main__":
    main()

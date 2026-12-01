
def clean_text(text: str) -> str:
    """
    Normalize document text without changing its Markdown structure.

    - Normalize Windows and legacy line endings to Unix line endings.
    - Remove unnecessary whitespace at the beginning and end.
    - Preserve headings, lists, code blocks, and internal formatting.
    """

    if not isinstance(text, str):
        raise TypeError("Document content must be a string.")

    text = text.replace("\r\n", "\n").replace("\r", "\n")

    return text.strip()

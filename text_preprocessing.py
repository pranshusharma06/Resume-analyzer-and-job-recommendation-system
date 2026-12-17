
import re
import unicodedata


def preprocess_text(text):

    if not text:
        return ""

    # 1. Normalize Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # 2. Remove null characters
    text = text.replace("\x00", "")

    # 3. Remove unwanted control characters
    text = "".join(
        char for char in text
        if char in "\n\t" or unicodedata.category(char)[0] != "C"
    )

    # 4. Replace multiple spaces and tabs with a single space
    text = re.sub(r"[ \t]+", " ", text)

    # 5. Remove unnecessary blank lines
    text = re.sub(r"\n\s*\n+", "\n", text)

    # 6. Remove leading and trailing spaces
    text = text.strip()

    return text

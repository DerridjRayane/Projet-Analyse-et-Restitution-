import re
def remove_html(text: str) -> str:
 return re.sub(r"<[^>]+>","", text)


def normalize_spaces(text: str) -> str:
    """
    text.split coupe le texte en mots en supprimant les espaces, puis join recolles ces mots avec un seul espace entre eux """
    return " ".join(text.split())

def lowercase_text(text: str) -> str:
    return text.lower()

def clean_text(
    text: str,
    remove_html_tags: bool = True,
    normalize_whitespace: bool = True,
    lowercase: bool = False
) -> str:

    if remove_html_tags:
        text = remove_html(text)

    if normalize_whitespace:
        text = normalize_spaces(text)

    if lowercase:
        text = lowercase_text(text)

    return text


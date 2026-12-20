from src.cleaning.preprocess import (
    remove_html,
    normalize_spaces,
    lowercase_text,
    clean_text
)
def test_remove_html():
    result = remove_html("<p>Excellent restaurant</p>")
    """
    asset signifie que le resultat attentu est celui la si c'est pas le cas déccanche une erreur"""
    assert result == "Excellent restaurant" 

def test_normalize_spaces():
    result = normalize_spaces("This   is  a   test.")
    assert result == "This is a test."

def test_lowercase_text():
    result = lowercase_text("This Is A Test.")
    assert result == "this is a test."
    
def test_clean_text():
    result = clean_text(
        "GOOD   FOOD <br> NICE",
        lowercase=True
    )

    assert result == "good food nice"       
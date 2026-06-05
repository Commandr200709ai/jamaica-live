from apps.my_draft_app import main as myapp


def test_analyze_text_empty():
    result = myapp.analyze_text("")
    assert result["words"] == 0
    assert result["chars"] == 0
    assert result["reversed"] == ""


def test_analyze_text_simple():
    text = "hello world from luke"
    result = myapp.analyze_text(text)
    assert result["words"] == 4
    assert result["chars"] == len(text)
    assert result["reversed"] == "luke from world hello"

from apps.assistant.behavior import Assistant


def test_greeting_response() -> None:
    assistant = Assistant("Commander")
    response = assistant.get_response("hello")
    assert "Hello" in response or "assistant" in response


def test_joke_response() -> None:
    assistant = Assistant()
    response = assistant.get_response("tell me a joke")
    assert response in assistant.jokes


def test_unknown_response() -> None:
    assistant = Assistant()
    response = assistant.get_response("what is the meaning of life?")
    assert response != ""

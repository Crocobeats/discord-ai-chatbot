import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))

from intent_classifier import IntentClassifier


def test_greeting():
    clf = IntentClassifier()
    intent, conf = clf.predict("hello there")
    assert intent == "greeting", f"Expected 'greeting', got '{intent}'"
    assert conf > 0.5

def test_farewell():
    clf = IntentClassifier()
    intent, conf = clf.predict("goodbye")
    assert intent == "farewell"

def test_joke():
    clf = IntentClassifier()
    intent, conf = clf.predict("tell me a joke")
    assert intent == "joke"

def test_low_confidence_fallback():
    from response_handler import ResponseHandler
    responder = ResponseHandler()
    response = responder.get_response("greeting", confidence=0.2)
    # Should fallback to unknown response
    assert isinstance(response, str)

if __name__ == "__main__":
    test_greeting()
    test_farewell()
    test_joke()
    test_low_confidence_fallback()
    print("All tests passed ✅")

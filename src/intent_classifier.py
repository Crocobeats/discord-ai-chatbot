import re
import pickle
import os
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import numpy as np

# Training data: (text, intent) pairs
TRAINING_DATA = [
    # greetings
    ("hello", "greeting"), ("hi there", "greeting"), ("hey", "greeting"),
    ("good morning", "greeting"), ("what's up", "greeting"), ("howdy", "greeting"),

    # farewells
    ("bye", "farewell"), ("goodbye", "farewell"), ("see you later", "farewell"),
    ("take care", "farewell"), ("cya", "farewell"),

    # help
    ("help", "help"), ("i need help", "help"), ("can you help me", "help"),
    ("what can you do", "help"), ("commands", "help"),

    # weather (example domain intent)
    ("what's the weather", "weather"), ("is it raining", "weather"),
    ("temperature today", "weather"), ("will it snow", "weather"),

    # jokes
    ("tell me a joke", "joke"), ("say something funny", "joke"),
    ("make me laugh", "joke"), ("joke please", "joke"),

    # thanks
    ("thank you", "thanks"), ("thanks", "thanks"), ("thx", "thanks"),
    ("appreciate it", "thanks"), ("cheers", "thanks"),

    # unknown
    ("asdfgh", "unknown"), ("random text here", "unknown"),
    ("zxcvbnm", "unknown"), ("1234 xyz", "unknown"),
]


class IntentClassifier:
    MODEL_PATH = "data/intent_model.pkl"

    def __init__(self):
        self.pipeline = Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), max_features=5000)),
            ("clf", LogisticRegression(max_iter=200, C=1.0))
        ])
        self._load_or_train()

    def _preprocess(self, text: str) -> str:
        text = text.lower().strip()
        text = re.sub(r"[^a-z0-9\s]", "", text)
        return text

    def _train(self):
        texts, labels = zip(*TRAINING_DATA)
        texts = [self._preprocess(t) for t in texts]
        X_train, X_test, y_train, y_test = train_test_split(
            texts, labels, test_size=0.2, random_state=42
        )
        self.pipeline.fit(X_train, y_train)
        preds = self.pipeline.predict(X_test)
        print(classification_report(y_test, preds))
        os.makedirs("data", exist_ok=True)
        with open(self.MODEL_PATH, "wb") as f:
            pickle.dump(self.pipeline, f)

    def _load_or_train(self):
        if os.path.exists(self.MODEL_PATH):
            with open(self.MODEL_PATH, "rb") as f:
                self.pipeline = pickle.load(f)
        else:
            self._train()

    def predict(self, text: str) -> tuple[str, float]:
        processed = self._preprocess(text)
        intent = self.pipeline.predict([processed])[0]
        proba = self.pipeline.predict_proba([processed])[0]
        confidence = float(np.max(proba))
        return intent, confidence

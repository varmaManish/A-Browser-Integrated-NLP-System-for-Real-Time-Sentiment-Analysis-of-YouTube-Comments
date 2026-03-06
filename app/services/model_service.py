import joblib
import os

# Path to ML folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
ML_DIR = os.path.join(BASE_DIR, "ml")

MODEL_PATH = os.path.join(ML_DIR, "model.pkl")
VECTORIZER_PATH = os.path.join(ML_DIR, "vectorizer.pkl")


class SentimentModel:
    def __init__(self):
        print("Loading sentiment model...")

        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError("model.pkl not found in ml folder")

        if not os.path.exists(VECTORIZER_PATH):
            raise FileNotFoundError("vectorizer.pkl not found in ml folder")

        self.model = joblib.load(MODEL_PATH)
        self.vectorizer = joblib.load(VECTORIZER_PATH)

        print("Model and vectorizer loaded successfully.")

    def predict(self, comments):
        """
        comments: list[str]
        """
        vectors = self.vectorizer.transform(comments)
        preds = self.model.predict(vectors)
        return preds.tolist()


# Singleton instance
sentiment_model = SentimentModel()
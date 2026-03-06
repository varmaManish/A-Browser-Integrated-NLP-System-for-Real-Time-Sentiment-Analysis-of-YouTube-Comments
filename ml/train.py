import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score

train_df = pd.read_csv("train_processed.csv")
test_df = pd.read_csv("test_processed.csv")

train_df = train_df.dropna()
test_df = test_df.dropna()

X_train = train_df["clean_comment"]
y_train = train_df["category"]

X_test = test_df["clean_comment"]
y_test = test_df["category"]

print("Train size:", len(X_train))
print("Test size:", len(X_test))

vectorizer = TfidfVectorizer(
    ngram_range=(1,2),
    max_features=60000,
    min_df=2,
    max_df=0.9
)

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

model = LogisticRegression(
    max_iter=2000,
    class_weight="balanced"
)

model.fit(X_train_vec, y_train)

preds = model.predict(X_test_vec)

print("\nAccuracy:", accuracy_score(y_test, preds))
print("\nReport:\n", classification_report(y_test, preds))

joblib.dump(model, "model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("\nModel saved successfully.")
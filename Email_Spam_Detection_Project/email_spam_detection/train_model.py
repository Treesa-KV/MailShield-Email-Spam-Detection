"""Train the MailShield email spam classification model."""
from pathlib import Path
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

BASE = Path(__file__).resolve().parent
DATA_PATH = BASE / "data" / "spam.csv"
MODEL_DIR = BASE / "models"
MODEL_DIR.mkdir(exist_ok=True)

def load_dataset():
    df = pd.read_csv(DATA_PATH)
    cols = {c.lower().strip(): c for c in df.columns}
    label_col = next((cols[c] for c in ("label", "v1", "category", "class") if c in cols), None)
    text_col = next((cols[c] for c in ("message", "v2", "text", "email", "content") if c in cols), None)
    if not label_col or not text_col:
        raise ValueError("CSV needs label/message columns (or v1/v2, category/text).")
    df = df[[label_col, text_col]].dropna()
    df.columns = ["label", "message"]
    df["label"] = df["label"].astype(str).str.lower().str.strip()
    df["message"] = df["message"].astype(str).str.strip()
    df = df[df["label"].isin(["ham", "spam", "not spam", "legitimate", "normal"])]
    df["target"] = df["label"].map(lambda x: 1 if x == "spam" else 0)
    df = df[df["message"].str.len() > 0].drop_duplicates(subset=["message"])
    if df["target"].nunique() != 2 or len(df) < 20:
        raise ValueError("Training data needs at least 20 messages and both Ham and Spam labels.")
    return df

def main():
    df = load_dataset()
    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(lowercase=True, stop_words="english",
                                  ngram_range=(1, 2), max_features=15000,
                                  sublinear_tf=True)),
        ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced"))
    ])
    pipeline.fit(df["message"], df["target"])
    joblib.dump(pipeline, MODEL_DIR / "spam_pipeline.joblib")
    print(f"Training completed using {len(df)} labeled messages.")
    print("Saved model: models/spam_pipeline.joblib")

if __name__ == "__main__":
    main()

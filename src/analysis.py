# src/analysis.py

from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

def generate_signals(df, top_n_words=10):
    vectorizer = TfidfVectorizer(max_features=100)
    tfidf_matrix = vectorizer.fit_transform(df["content"])
    words = vectorizer.get_feature_names_out()

    # Get total TF-IDF score for each tweet
    df["signal_strength"] = tfidf_matrix.sum(axis=1).A1  # A1 converts sparse matrix row to flat array

    # Optional: extract top words contributing to signals
    top_words = sorted(zip(words, tfidf_matrix.sum(axis=0).A1), key=lambda x: x[1], reverse=True)[:top_n_words]
    print("🔎 Top Signal Words:")
    for word, score in top_words:
        print(f"{word}: {score:.2f}")

    return df

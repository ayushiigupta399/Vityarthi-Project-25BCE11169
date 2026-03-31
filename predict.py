import os
import sys
import pickle
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
 
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)
 
from config import VECTORIZER_PATH, TFIDF_PATH, COSINE_SIM_PATH, MOVIES_DF_PATH
 
 
def genre_tokenizer(x):
    return [g.strip() for g in x.split(",")]
 
 
def load_model():
    """Load all saved model files."""
    with open(VECTORIZER_PATH, "rb") as f:
        vectorizer = pickle.load(f)
    with open(TFIDF_PATH, "rb") as f:
        tfidf_matrix = pickle.load(f)
    with open(COSINE_SIM_PATH, "rb") as f:
        cosine_sim = pickle.load(f)
    with open(MOVIES_DF_PATH, "rb") as f:
        df = pickle.load(f)
    return vectorizer, tfidf_matrix, cosine_sim, df
 
 
def recommend_by_genres(selected_genres, top_n=10):
    """Recommend movies based on user-selected genres using TF-IDF + Cosine Similarity."""
    vectorizer, tfidf_matrix, cosine_sim, df = load_model()
 
    user_input = ", ".join(selected_genres)
    user_vector = vectorizer.transform([user_input])
    scores = cosine_similarity(user_vector, tfidf_matrix).flatten()
    top_indices = scores.argsort()[::-1][:top_n]
 
    results = []
    for idx in top_indices:
        score = scores[idx]
        if score > 0:
            results.append({
                "title": df.iloc[idx]["title"],
                "genres": df.iloc[idx]["genres"],
                "score": round(float(score), 4)
            })
    return results
 
 
def recommend_by_title(movie_title, top_n=10):
    """Recommend movies similar to a given title."""
    vectorizer, tfidf_matrix, cosine_sim, df = load_model()
 
    matches = df[df["title"].str.lower() == movie_title.lower()]
    if matches.empty:
        matches = df[df["title"].str.lower().str.contains(movie_title.lower())]
 
    if matches.empty:
        print(f"❌ Movie '{movie_title}' not found in dataset.")
        return []
 
    idx = matches.index[0]
    print(f"🎬 Found: {df.iloc[idx]['title']}")
 
    scores = cosine_sim[idx]
    top_indices = scores.argsort()[::-1][1:top_n+1]
 
    results = []
    for i in top_indices:
        results.append({
            "title": df.iloc[i]["title"],
            "genres": df.iloc[i]["genres"],
            "score": round(float(scores[i]), 4)
        })
    return results
 
 
if __name__ == "__main__":
    print("🎯 Testing genre-based recommendation...")
    results = recommend_by_genres(["action", "comedy"], top_n=5)
    for r in results:
        print(r)
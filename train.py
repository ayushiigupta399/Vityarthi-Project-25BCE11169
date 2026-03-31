import os
import sys
import pickle
 
# Fix path so local modules are always found
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)
 
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from preprocess import load_and_clean
from predict import genre_tokenizer
from config import MODEL_DIR, VECTORIZER_PATH, TFIDF_PATH, COSINE_SIM_PATH, MOVIES_DF_PATH
 
 
def train():
    print("\n🚀 Starting training...\n")
 
    # Step 1: Load cleaned data
    df = load_and_clean()
 
    # Step 2: Build TF-IDF matrix on genres
    print("\n🔢 Building TF-IDF matrix...")
    vectorizer = TfidfVectorizer(
        tokenizer=genre_tokenizer,
        lowercase=True
    )
    tfidf_matrix = vectorizer.fit_transform(df["genres"])
    print(f"✅ TF-IDF matrix shape: {tfidf_matrix.shape}")
 
    # Step 3: Compute cosine similarity
    print("\n📐 Computing Cosine Similarity matrix...")
    cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
    print(f"✅ Cosine Similarity matrix shape: {cosine_sim.shape}")
 
    # Step 4: Save everything to model/ folder
    print("\n💾 Saving model files...")
    os.makedirs(MODEL_DIR, exist_ok=True)
 
    with open(VECTORIZER_PATH, "wb") as f:
        pickle.dump(vectorizer, f)
 
    with open(TFIDF_PATH, "wb") as f:
        pickle.dump(tfidf_matrix, f)
 
    with open(COSINE_SIM_PATH, "wb") as f:
        pickle.dump(cosine_sim, f)
 
    with open(MOVIES_DF_PATH, "wb") as f:
        pickle.dump(df, f)
 
    print("✅ Model saved successfully!")
    print("\n📁 Files saved in model/:")
    print("   ├── vectorizer.pkl")
    print("   ├── tfidf_matrix.pkl")
    print("   ├── cosine_sim.pkl")
    print("   └── movies_df.pkl")
    print("\n🎉 Training complete!\n")
 
 
if __name__ == "__main__":
    train()
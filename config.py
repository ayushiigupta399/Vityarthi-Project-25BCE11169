"""Configuration constants for the Movie Recommendation project."""
 
import os
 
# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
 
# Data paths
DATASET_PATH = os.path.join(BASE_DIR, "src", "dataset", "movies.csv")
 
# Model paths
MODEL_DIR        = os.path.join(BASE_DIR, "model")
VECTORIZER_PATH  = os.path.join(MODEL_DIR, "vectorizer.pkl")
TFIDF_PATH       = os.path.join(MODEL_DIR, "tfidf_matrix.pkl")
COSINE_SIM_PATH  = os.path.join(MODEL_DIR, "cosine_sim.pkl")
MOVIES_DF_PATH   = os.path.join(MODEL_DIR, "movies_df.pkl")
 
# Logs
LOGS_DIR = os.path.join(BASE_DIR, "logs")
 
# Recommendation parameters
TOP_N_RECOMMENDATIONS = 10
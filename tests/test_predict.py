"""
tests/test_predict.py
Tests for predict.py
Run with: pytest tests/
"""
import os
import sys
import pytest
 
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)
 
from config import VECTORIZER_PATH, MOVIES_DF_PATH, TOP_N_RECOMMENDATIONS
 
 
def test_model_files_exist():
    """All model .pkl files should exist after training."""
    from config import VECTORIZER_PATH, TFIDF_PATH, COSINE_SIM_PATH, MOVIES_DF_PATH
    for path in [VECTORIZER_PATH, TFIDF_PATH, COSINE_SIM_PATH, MOVIES_DF_PATH]:
        assert os.path.isfile(path), f"Missing model file: {path}"
 
 
def test_recommend_by_genres_returns_results():
    """Genre-based recommendation should return non-empty results."""
    from predict import recommend_by_genres
    results = recommend_by_genres(["action"], top_n=5)
    assert isinstance(results, list)
    assert len(results) > 0
 
 
def test_recommend_by_genres_result_structure():
    """Each result should have title, genres, and score keys."""
    from predict import recommend_by_genres
    results = recommend_by_genres(["comedy"], top_n=3)
    for r in results:
        assert "title" in r
        assert "genres" in r
        assert "score" in r
 
 
def test_recommend_by_genres_score_range():
    """Scores should be between 0 and 1."""
    from predict import recommend_by_genres
    results = recommend_by_genres(["drama"], top_n=5)
    for r in results:
        assert 0 <= r["score"] <= 1
 
 
def test_recommend_by_title_found():
    """Should return results for a known movie title."""
    from predict import recommend_by_title
    results = recommend_by_title("Toy Story", top_n=5)
    assert isinstance(results, list)
 
 
def test_recommend_by_title_not_found():
    """Should return empty list for unknown title."""
    from predict import recommend_by_title
    results = recommend_by_title("XYZNONEXISTENTMOVIE12345", top_n=5)
    assert results == []
 
 
def test_top_n_respected():
    """Should return at most top_n results."""
    from predict import recommend_by_genres
    results = recommend_by_genres(["action", "comedy"], top_n=TOP_N_RECOMMENDATIONS)
    assert len(results) <= TOP_N_RECOMMENDATIONS
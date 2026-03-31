"""
tests/test_preprocess.py
Tests for preprocess.py
Run with: pytest tests/
"""
import os
import sys
import pytest
 
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)
 
 
def test_load_and_clean_returns_dataframe():
    """load_and_clean() should return a non-empty DataFrame."""
    from preprocess import load_and_clean
    import pandas as pd
    df = load_and_clean()
    assert isinstance(df, pd.DataFrame)
    assert len(df) > 0
 
 
def test_required_columns_exist():
    """DataFrame should have title and genres columns."""
    from preprocess import load_and_clean
    df = load_and_clean()
    assert "title" in df.columns
    assert "genres" in df.columns
 
 
def test_no_null_values():
    """No nulls should exist after cleaning."""
    from preprocess import load_and_clean
    df = load_and_clean()
    assert df["title"].isnull().sum() == 0
    assert df["genres"].isnull().sum() == 0
 
 
def test_no_duplicates():
    """No duplicate titles after cleaning."""
    from preprocess import load_and_clean
    df = load_and_clean()
    assert df["title"].duplicated().sum() == 0
 
 
def test_genres_are_lowercase():
    """All genres should be lowercase after cleaning."""
    from preprocess import load_and_clean
    df = load_and_clean()
    assert all(df["genres"] == df["genres"].str.lower())
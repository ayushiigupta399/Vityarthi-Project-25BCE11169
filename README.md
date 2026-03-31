# AIML Vityarthi BYOP — 25BCE11169
# Movie Recommendation System

![Python](https://img.shields.io/badge/Python-3.7%2B-blue?logo=python)
![scikit-learn](https://img.shields.io/badge/scikit--learn-TF--IDF-orange?logo=scikit-learn)
![License](https://img.shields.io/badge/License-Academic-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

---

##  Overview

This project builds a **content-based movie recommendation engine**. It processes a movie dataset, builds a TF-IDF matrix on genres, computes cosine similarity between movies, and recommends films based on either selected genres or a movie title.

-  Recommendation modes: **By Genre** and **By Title**
-  Algorithm: **TF-IDF + Cosine Similarity**
-  Dataset: **9,737 movies** after cleaning
-  TF-IDF Matrix Shape: **(9737, 951)**
-  Cosine Similarity Matrix: **(9737 × 9737)**
-  Interactive CLI with menu-driven interface

---

## Key Features

- Dataset loading, cleaning, and preprocessing
- TF-IDF vectorization of movie genres
- Cosine similarity matrix for movie-to-movie comparison
- Genre-based and title-based recommendations
- Interactive CLI interface with menu
- Centralized configuration via `config.py`
- Full test coverage with `pytest`

---

## Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Project Structure](#-project-structure)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Usage](#-usage)
- [How It Works](#-how-it-works)
- [Model Files](#-model-files)
- [Workflow](#-workflow)
- [System Performance](#-system-performance)
- [Running Tests](#-running-tests)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)
- [Notes](#-notes)

---

##  Project Structure

```
movie-recommendation/
├── src/
│   └── dataset/
│       └── movies.csv              # Raw movie dataset (9,742 movies)
├── model/
│   ├── vectorizer.pkl              # Trained TF-IDF vectorizer
│   ├── tfidf_matrix.pkl            # TF-IDF feature matrix (9737 x 951)
│   ├── cosine_sim.pkl              # Cosine similarity matrix (9737 x 9737)
│   └── movies_df.pkl               # Cleaned movies dataframe
├── tests/
│   ├── __init__.py
│   ├── test_predict.py             # Tests for recommendation logic
│   └── test_preprocess.py         # Tests for preprocessing pipeline
├── config.py                       # Centralized paths and parameters
├── main.py                         # CLI entrypoint
├── predict.py                      # Recommendation functions
├── preprocess.py                   # Data loading and cleaning
├── train.py                        # Model training and saving
├── utils.py                        # Display and input helpers
├── pytest.ini                      # Pytest configuration
├── requirements.txt
└── README.md
```

---

##  Requirements

| Requirement | Version |
|-------------|---------|
| Python | 3.7+ |
| pandas | ≥1.3.0 |
| numpy | ≥1.21.0 |
| scikit-learn | ≥1.0.0 |
| pytest | ≥7.0.0 |

- **Hardware**: Standard PC with at least 4 GB RAM
- **Storage**: ~1 GB for dataset and model files (cosine similarity matrix is large)

---

##  Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ayushiigupta399/Vityarthi-Project-25BCE11169.git
   cd Vityarthi-Project-25BCE11169
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv

   # Windows
   .venv\Scripts\activate

   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify setup:**
   ```bash
   python train.py
   ```

---

##  Usage

### Step 1 — Train the Model
```bash
python train.py
```
Builds the TF-IDF matrix and cosine similarity matrix, saves all model files to `model/`.

Expected output:
```
 Starting training...
 Loading dataset...
 Raw data shape: (9742, 3)
 Cleaned data: 9737 movies ready!
 TF-IDF matrix shape: (9737, 951)
 Cosine Similarity matrix shape: (9737, 9737)
 Training complete!
```

### Step 2 — Run the App
```bash
python main.py
```
Opens the interactive CLI menu:
```
╔══════════════════════════════════════════════╗
║          MOVIE RECOMMENDATION SYSTEM       ║
║           TF-IDF + Cosine Similarity         ║
╚══════════════════════════════════════════════╝

  MAIN MENU
───────────────────────────────────
  1. Recommend by Genre/Mood
  2. Recommend by Movie Title
  3. Exit
───────────────────────────────────
```

### Recommend by Genre
```
Enter choice: 1
Available genres: Action, Comedy, Drama, Romance...
Your choice: 1,3
How many recommendations? 10
```

### Recommend by Title
```
Enter choice: 2
Enter a movie title: Toy Story
How many recommendations? 10
 Found: Toy Story (1995)
 Movies similar to: Toy Story
```

---

##  How It Works

### 1. Preprocessing (`preprocess.py`)
- Loads `movies.csv` from `src/dataset/`
- Keeps only `title` and `genres` columns
- Removes nulls, duplicates, and cleans whitespace
- Lowercases all genre text
- Resets index for clean alignment

### 2. Training (`train.py`)
- Builds a **TF-IDF matrix** on movie genres using `TfidfVectorizer`
- Computes a **Cosine Similarity matrix** between all 9,737 movies
- Saves vectorizer, matrix, similarity scores, and dataframe as `.pkl` files to `model/`

### 3. Recommendation (`predict.py`)

**By Genre:**
- User selects genres (e.g. action, comedy)
- Input is transformed using the same TF-IDF vectorizer
- Cosine similarity computed between user input and all movies
- Top-N most similar movies returned with scores

**By Title:**
- User enters a movie title
- Exact or partial match found in dataset
- Movies most similar to it returned using precomputed cosine similarity matrix
- The input movie itself is excluded from results

### 4. How TF-IDF + Cosine Similarity Works

| Step | What Happens |
|------|-------------|
| TF-IDF Vectorization | Converts genre text into numerical feature vectors |
| Cosine Similarity | Measures angle between vectors — closer to 1 = more similar |
| Ranking | Movies sorted by similarity score descending |
| Filtering | Only movies with score > 0 returned for genre queries |

---

##  Model Files

| File | Purpose | Size |
|------|---------|------|
| `model/vectorizer.pkl` | Trained TF-IDF vectorizer | Small |
| `model/tfidf_matrix.pkl` | TF-IDF feature matrix (9737 × 951) | Medium |
| `model/cosine_sim.pkl` | Cosine similarity matrix (9737 × 9737) | ~723 MB |
| `model/movies_df.pkl` | Cleaned movies dataframe | Small |

>  Model files are excluded from GitHub due to size limits. Run `python train.py` to regenerate them locally.

---

##  Workflow

```
Raw Data (movies.csv) → Preprocessing → Cleaned Data (9,737 movies)
                                                  ↓
              TF-IDF Vectorization → Feature Matrix (9737 × 951)
                                                  ↓
         Cosine Similarity Computation → Similarity Matrix (9737 × 9737)
                                                  ↓
              Save Models (.pkl files) → model/ folder
                                                  ↓
         User Input (genre or title) → Top-N Recommendations
```

---

##  System Performance

| Metric | Value |
|--------|-------|
| Raw dataset size | 9,742 movies |
| After cleaning | 9,737 movies |
| Unique genres/tokens | 951 |
| TF-IDF matrix shape | 9737 × 951 |
| Cosine similarity matrix | 9737 × 9737 |
| Recommendation speed | < 1 second |
| Supported genres | 15+ categories |

---

##  Running Tests

Run all tests:
```bash
pytest tests/ -v
```

Run specific test file:
```bash
pytest tests/test_predict.py -v
pytest tests/test_preprocess.py -v
```

Run with coverage:
```bash
pytest tests/ --cov=. --cov-report=term-missing
```

Tests cover:
- Model files existence after training
- Genre-based recommendation results and structure
- Score range validation (0 to 1)
- Title-based recommendation for known and unknown titles
- Top-N count enforcement
- Data cleaning correctness

---

##  Troubleshooting

| Problem | Solution |
|---------|----------|
| `Model not found` error | Run `python train.py` first |
| `movies.csv not found` | Ensure `src/dataset/movies.csv` exists |
| `pytest` import errors | Activate venv and run `pip install -r requirements.txt` |
| Movie title not found | Try partial title or check spelling |
| Out of memory error | Free up RAM — cosine matrix needs ~1 GB |
| `pytest` verbose debug | Run `pytest tests/ -v --maxfail=1` |

---

##  Contributing

1. Fork the repository
2. Create a branch: `git checkout -b feature/your-feature`
3. Add tests for your changes in `tests/`
4. Commit: `git commit -m "feat: add your feature"`
5. Submit a Pull Request

---

##  Notes

- Model files are excluded from Git due to size — regenerate with `python train.py`
- Cosine similarity matrix is ~723 MB — ensure sufficient disk space
- Recommendation quality depends on genre data richness in dataset
- Partial title matching supported for flexible search

---

##  Key Functions

- `load_and_clean()`: Loads and preprocesses raw movie data from CSV
- `train()`: Builds TF-IDF matrix, computes cosine similarity, saves all model files
- `recommend_by_genres()`: Returns top-N movies matching selected genres
- `recommend_by_title()`: Returns top-N movies similar to a given title
- `load_model()`: Loads all saved `.pkl` model files
- `print_banner()`: Displays application header
- `print_results()`: Formats and displays recommendation results
- `get_genre_choice()`: Handles genre selection input from user
- `parse_genre_input()`: Parses genre numbers or text input

---

##  License

This project is submitted as part of an **AIML course assignment** at VIT Bhopal University.

---

##  Contact

**Ayushi Gupta**
-  Email: ayushiigupta399@gmail.com
-  GitHub: [@ayushiigupta399](https://github.com/ayushiigupta399)

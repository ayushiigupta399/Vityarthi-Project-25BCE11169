# 🎬 Movie Recommendation System
 
![Python](https://img.shields.io/badge/Python-3.7%2B-blue?logo=python)
![scikit-learn](https://img.shields.io/badge/scikit--learn-TF--IDF-orange?logo=scikit-learn)
![License](https://img.shields.io/badge/License-Academic-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)
 
> A content-based movie recommendation system using TF-IDF vectorization and Cosine Similarity on movie genres.
 
**AIML Vityarthi BYOP — 25BAI11043**
 
---
 
## 📖 Overview
 
This project builds a **content-based movie recommendation engine**. It processes a movie dataset, builds a TF-IDF matrix on genres, computes cosine similarity between movies, and recommends films based on either selected genres or a movie title.
 
- 🎭 Recommendation modes: **By Genre** and **By Title**
- 🤖 Algorithm: **TF-IDF + Cosine Similarity**
- 🎬 Interactive CLI with menu-driven interface
 
---
 
## ✨ Key Features
 
- Dataset loading, cleaning, and preprocessing
- TF-IDF vectorization of movie genres
- Cosine similarity matrix for movie-to-movie comparison
- Genre-based and title-based recommendations
- Interactive CLI interface
- Full test coverage with `pytest`
 
---
 
## 📋 Table of Contents
 
- [Project Structure](#-project-structure)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Usage](#-usage)
- [How It Works](#-how-it-works)
- [Running Tests](#-running-tests)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)
 
---
 
## 📁 Project Structure
 
```
movie-recommendation/
├── src/
│   └── dataset/
│       └── movies.csv              # Raw movie dataset
├── model/
│   ├── vectorizer.pkl              # Trained TF-IDF vectorizer
│   ├── tfidf_matrix.pkl            # TF-IDF feature matrix
│   ├── cosine_sim.pkl              # Cosine similarity matrix
│   └── movies_df.pkl               # Cleaned movies dataframe
├── tests/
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
 
## 📦 Requirements
 
| Requirement | Version |
|-------------|---------|
| Python | 3.7+ |
| pandas | ≥1.3.0 |
| numpy | ≥1.21.0 |
| scikit-learn | ≥1.0.0 |
| pytest | ≥7.0.0 |
 
---
 
## ⚙️ Installation
 
1. **Clone the repository:**
   ```bash
   git clone https://github.com/ayushiigupta399/your-repo-name.git
   cd movie-recommendation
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
 
---
 
## 🚀 Usage
 
### Step 1 — Train the Model
```bash
python train.py
```
Builds the TF-IDF matrix and cosine similarity matrix, saves all model files to `model/`.
 
### Step 2 — Run the App
```bash
python main.py
```
Opens the interactive CLI menu:
```
╔══════════════════════════════════════════════╗
║        🎬  MOVIE RECOMMENDATION SYSTEM       ║
║           TF-IDF + Cosine Similarity         ║
╚══════════════════════════════════════════════╝
 
📌 MAIN MENU
───────────────────────────────────
  1. Recommend by Genre/Mood
  2. Recommend by Movie Title
  3. Exit
───────────────────────────────────
```
 
---
 
## 🔍 How It Works
 
### 1. Preprocessing (`preprocess.py`)
- Loads `movies.csv` from `src/dataset/`
- Keeps only `title` and `genres` columns
- Removes nulls, duplicates, and cleans whitespace
- Lowercases all genre text
 
### 2. Training (`train.py`)
- Builds a **TF-IDF matrix** on movie genres
- Computes a **Cosine Similarity matrix** between all movies
- Saves vectorizer, matrix, similarity scores, and dataframe as `.pkl` files
 
### 3. Recommendation (`predict.py`)
 
**By Genre:**
- User selects genres (e.g. action, comedy)
- Input is transformed using the same TF-IDF vectorizer
- Cosine similarity computed between user input and all movies
- Top-N most similar movies returned
 
**By Title:**
- User enters a movie title
- Exact or partial match found in dataset
- Movies most similar to it (by genre) returned using precomputed cosine similarity
 
---
 
## 🧪 Running Tests
 
```bash
pytest tests/ -v
```
 
Run with coverage:
```bash
pytest tests/ --cov=. --cov-report=term-missing
```
 
---
 
## 🛠️ Troubleshooting
 
| Problem | Solution |
|---------|----------|
| `Model not found` error | Run `python train.py` first |
| `movies.csv not found` | Ensure `src/dataset/movies.csv` exists |
| `pytest` import errors | Activate venv and run `pip install -r requirements.txt` |
| Movie title not found | Try partial title or check spelling |
 
---
 
## 🤝 Contributing
 
1. Fork the repository
2. Create a branch: `git checkout -b feature/your-feature`
3. Add tests for your changes
4. Submit a Pull Request
 
---
 
## 📝 License
 
This project is submitted as part of an **AIML course assignment** at VIT Bhopal University.
 
---
 
## 📬 Contact
 
**Ayushi Gupta**
- 🐙 GitHub: [@ayushiigupta399](https://github.com/ayushiigupta399)
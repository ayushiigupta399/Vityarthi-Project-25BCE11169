import os
import sys

# Fix Unicode encoding for Windows
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

from utils import print_banner, print_results, get_genre_choice, parse_genre_input
from predict import recommend_by_genres, recommend_by_title, genre_tokenizer


# All common genres — will also be auto-detected from dataset
DEFAULT_GENRES = [
    "action", "comedy", "drama", "romance", "thriller",
    "horror", "sci-fi", "animation", "adventure", "fantasy",
    "mystery", "documentary", "crime", "family", "biography"
]


def check_model_exists():
    """Check if model files are present."""
    required = [
        "model/vectorizer.pkl",
        "model/tfidf_matrix.pkl",
        "model/cosine_sim.pkl",
        "model/movies_df.pkl"
    ]
    return all(os.path.exists(f) for f in required)


def menu():
    print_banner()

    # Check if model is trained
    if not check_model_exists():
        print("⚠️  Model not found! You need to train first.\n")
        print("👉 Run this command:")
        print("   python -m src.train\n")
        sys.exit(1)

    while True:
        print("\n📌 MAIN MENU")
        print("─" * 35)
        print("  1. Recommend by Genre/Mood")
        print("  2. Recommend by Movie Title")
        print("  3. Exit")
        print("─" * 35)

        choice = input("\nEnter choice (1/2/3): ").strip()

        if choice == "1":
            genre_based_flow()

        elif choice == "2":
            title_based_flow()

        elif choice == "3":
            print("\n👋 Goodbye! Enjoy your movies 🎬\n")
            break

        else:
            print("❌ Invalid choice. Please enter 1, 2 or 3.")


def genre_based_flow():
    print("\n🎭 GENRE / MOOD BASED RECOMMENDATION")
    print("─" * 40)

    user_choice = get_genre_choice(DEFAULT_GENRES)
    selected = parse_genre_input(user_choice, DEFAULT_GENRES)

    if not selected:
        print("\n❌ No valid genres selected. Please try again.")
        return

    print(f"\n✅ Selected genres: {', '.join(selected)}")

    try:
        top_n = int(input("🔢 How many recommendations? (default 10): ").strip() or "10")
    except ValueError:
        top_n = 10

    print("\n⏳ Finding best matches...")
    results = recommend_by_genres(selected, top_n=top_n)
    print_results(results, heading=f"🎯 Top {top_n} Recommendations for: {', '.join(selected)}")


def title_based_flow():
    print("\n🎬 TITLE BASED RECOMMENDATION")
    print("─" * 40)

    title = input("Enter a movie title: ").strip()

    if not title:
        print("❌ No title entered.")
        return

    try:
        top_n = int(input("🔢 How many recommendations? (default 10): ").strip() or "10")
    except ValueError:
        top_n = 10

    print("\n⏳ Finding similar movies...")
    results = recommend_by_title(title, top_n=top_n)
    print_results(results, heading=f"🎯 Movies similar to: {title}")


if __name__ == "__main__":
    menu()
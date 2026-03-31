def print_banner():
    print("""
╔══════════════════════════════════════════════╗
║        🎬  MOVIE RECOMMENDATION SYSTEM       ║
║           TF-IDF + Cosine Similarity         ║
╚══════════════════════════════════════════════╝
    """)


def print_results(results, heading="🎯 Top Recommendations"):
    if not results:
        print("\n❌ No recommendations found. Try different genres.\n")
        return

    print(f"\n{heading}")
    print("─" * 55)
    print(f"{'#':<4} {'Title':<35} {'Score':<8} Genres")
    print("─" * 55)

    for i, movie in enumerate(results, 1):
        title = movie["title"][:33] + ".." if len(movie["title"]) > 33 else movie["title"]
        genres = movie["genres"][:30] + ".." if len(movie["genres"]) > 30 else movie["genres"]
        score = movie["score"]
        print(f"{i:<4} {title:<35} {score:<8} {genres}")

    print("─" * 55)
    print(f"✅ {len(results)} movies found.\n")


def get_genre_choice(available_genres):
    """Display genre menu and get user selection."""
    print("\n🎭 Available Genres:")
    print("─" * 40)
    for i, genre in enumerate(available_genres, 1):
        print(f"  {i:>2}. {genre.title()}")
    print("─" * 40)

    print("\n👉 Enter genre numbers separated by commas (e.g. 1,3,5)")
    print("   Or type genre names directly (e.g. action, comedy)")

    choice = input("\nYour choice: ").strip()
    return choice


def parse_genre_input(choice, available_genres):
    """Parse user genre input — numbers or text."""
    selected = []

    # Check if input is numbers
    parts = [p.strip() for p in choice.split(",")]

    for part in parts:
        if part.isdigit():
            idx = int(part) - 1
            if 0 <= idx < len(available_genres):
                selected.append(available_genres[idx])
        else:
            # Treat as genre name
            if part.lower() in [g.lower() for g in available_genres]:
                selected.append(part.lower())

    return selected
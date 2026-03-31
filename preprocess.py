import pandas as pd
import os

def load_and_clean():
    # Path to dataset
    dataset_path = os.path.join("src", "dataset", "movies.csv")

    print("📂 Loading dataset...")
    df = pd.read_csv(dataset_path)

    print(f"📊 Raw data shape: {df.shape}")
    print(f"📋 Columns found: {list(df.columns)}")

    # Keep only title and genres
    df = df[["title", "genres"]]

    # Drop missing values
    df = df.dropna(subset=["title", "genres"])

    # Clean whitespace
    df["title"] = df["title"].str.strip()
    df["genres"] = df["genres"].str.strip().str.lower()

    # Remove duplicates
    df = df.drop_duplicates(subset=["title"])

    # Reset index
    df = df.reset_index(drop=True)

    print(f"✅ Cleaned data: {len(df)} movies ready!")
    return df


if __name__ == "__main__":
    df = load_and_clean()
    print("\n🎬 Sample data:")
    print(df.head(10))
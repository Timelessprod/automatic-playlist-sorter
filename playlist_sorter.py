import sys
import os
import pandas as pd
from pandas import DataFrame
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics.pairwise import cosine_similarity
from typing import List
import numpy as np


def load_and_clean_csv(file_path: str, feature_cols: List[str]) -> DataFrame:
    """
    Load the playlist CSV file and clean it by dropping rows with missing feature data.

    Args:
        file_path: Path to the CSV file.
        feature_cols: List of musical feature column names to retain.

    Returns:
        Cleaned pandas DataFrame with relevant features and metadata.
    """
    try:
        df: DataFrame = pd.read_csv(file_path)
    except FileNotFoundError:
        print(f"The file {file_path} does not exists.")
        sys.exit(1)

    cleaned_df: DataFrame = df.dropna(subset=feature_cols)
    return cleaned_df


def normalize_features(df: DataFrame, feature_cols: List[str]) -> DataFrame:
    """
    Normalize musical features to a 0–1 scale using MinMaxScaler.

    Args:
        df: DataFrame containing raw musical features.
        feature_cols: List of features to normalize.

    Returns:
        DataFrame with normalized feature values.
    """
    scaler = MinMaxScaler()
    scaled_df = df.copy()
    scaled_df[feature_cols] = scaler.fit_transform(df[feature_cols])
    return scaled_df


def reorder_playlist(df: pd.DataFrame, features: List[str]) -> List[int]:
    """
    Reorder tracks using a greedy cosine similarity chaining algorithm.

    Args:
        df: Normalized DataFrame of tracks.
        features: List of musical features to use for similarity.

    Returns:
        List of row indices representing the optimal track order.
    """
    start_idx = df['Energy'].idxmin()
    ordered = [start_idx]
    remaining = set(df.index) - {start_idx}

    while remaining:
        last_vec = df.loc[ordered[-1], features].values.reshape(1, -1)
        rest_df = df.loc[list(remaining), features]
        similarities = cosine_similarity(last_vec, rest_df)[0]
        next_idx = rest_df.index[np.argmax(similarities)]
        ordered.append(next_idx)
        remaining.remove(next_idx)

    return ordered


def save_playlist(
    df_original: pd.DataFrame,
    order: List[int],
    output_file: str,
    columns: List[str]
) -> None:
    """
    Save the ordered playlist to a text file.

    Args:
        df_original: The original DataFrame with full metadata.
        order: List of indices representing the new playlist order.
        output_file: Path to the output file.
        columns: Metadata columns to include in the output.
    """
    playlist = df_original.loc[order, columns]
    lines = playlist.apply(
        lambda row: f"{row['Track Name']} - {row['Artist Name(s)']}", axis=1
    )

    with open(output_file, "w", encoding="utf-8") as f:
        f.writelines(f"{line}\n" for line in lines)


def generate_output_filename(input_path: str) -> str:
    """
    Generate output filename by appending '_output' before the file extension.

    Args:
        input_path: The path to the input CSV file.

    Returns:
        Output file path with '_output' suffix.
    """
    base, _ = os.path.splitext(input_path)
    return f"{base}_output.txt"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python script.py <playlist.csv>")
        sys.exit(1)

    input_csv = sys.argv[1]
    output_txt = generate_output_filename(input_csv)

    FEATURE_COLUMNS = [
        "Danceability",
        "Energy",
        "Tempo",
        "Valence",
        "Liveness",
        "Acousticness",
        "Instrumentalness"
    ]
    META_COLUMNS = ["Track Name", "Artist Name(s)"]

    df_clean = load_and_clean_csv(input_csv, FEATURE_COLUMNS)
    df_scaled = normalize_features(df_clean, FEATURE_COLUMNS)
    playlist_order = reorder_playlist(df_scaled, FEATURE_COLUMNS)
    save_playlist(df_clean, playlist_order, output_txt, META_COLUMNS)

    print(f"Reordered playlist saved to: {output_txt}")

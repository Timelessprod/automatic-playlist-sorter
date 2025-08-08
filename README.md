# Automatic Playlist Sorter

This script reorders a playlist of music tracks (from a CSV export) to create smooth transitions and build musical
energy over time.

There won’t be a DJ, but this script acts like one: blending musical styles, avoiding jarring transitions, and
gradually ramping up the energy to keep the vibe alive.

## How It Works

The script analyzes audio features (like **energy**, **danceability**, **valence**, etc.) for each track and reorders 
them using a **greedy cosine similarity algorithm** to create a smooth, DJ-like progression.

Key Features:

- Starts from a low-energy track and builds momentum.
- Avoids sudden genre or mood shifts by chaining sonically similar tracks.
- Outputs a clean, ordered track list in the format `Track Name - Artist`, one track per line

## Installation

### 1. Export your playlist

Use https://exportify.net/ to export your playlist as a `.csv` file.

This amazing website will not only list track names, artists and album but will also include various metadata used by
the script to organize tracks.

### 2. Clone this repo

Make sure you have your CSV file in the same directory.

### 3. Create a virtual environment (optional but recommended)

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## How to Run

Simply run the command below after replacing `playlist.csv` with the actual name of your CSV file.:

```bash
python playlist_organizer.py playlist.csv
```

This will generate a new file whose name will be the same as the one of the CSV file provided but with a `_output`
suffix. For example with above command the output file will be `playlist_output.txt`.

Each line will look like:

```
Rock That Body - Black Eyed Peas
The Show Must Go On - Queen
...
```

## Input File Format

The input CSV (`lemonbbq.csv`) should include the following columns:

* `Track Name`
* `Artist Name(s)`
* `Danceability`
* `Energy`
* `Tempo`
* `Valence`
* `Liveness`
* `Acousticness`
* `Instrumentalness`

These fields are automatically populated by https://exportify.net/ or some other playlist exporters.

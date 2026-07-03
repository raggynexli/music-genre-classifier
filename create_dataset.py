"""
Generates a realistic music_genres.csv dataset with 800 tracks across 8 genres.
Uses numpy to simulate audio features like those from the Spotify API / GTZAN dataset.
"""
import numpy as np
import pandas as pd
import os

np.random.seed(42)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

GENRES = {
    "Pop":        dict(tempo=(110,130), energy=(0.65,0.90), danceability=(0.65,0.90),
                       loudness=(-7,-3),  speechiness=(0.04,0.12), acousticness=(0.05,0.35),
                       instrumentalness=(0.00,0.05), liveness=(0.08,0.25), valence=(0.55,0.90)),
    "Rock":       dict(tempo=(120,160), energy=(0.70,0.95), danceability=(0.40,0.65),
                       loudness=(-8,-3),  speechiness=(0.03,0.10), acousticness=(0.02,0.25),
                       instrumentalness=(0.02,0.40), liveness=(0.10,0.40), valence=(0.35,0.70)),
    "Jazz":       dict(tempo=(70,140),  energy=(0.25,0.60), danceability=(0.35,0.65),
                       loudness=(-15,-6), speechiness=(0.03,0.08), acousticness=(0.40,0.90),
                       instrumentalness=(0.30,0.90), liveness=(0.08,0.30), valence=(0.30,0.70)),
    "Classical":  dict(tempo=(50,120),  energy=(0.10,0.50), danceability=(0.15,0.45),
                       loudness=(-25,-8), speechiness=(0.03,0.06), acousticness=(0.70,0.99),
                       instrumentalness=(0.70,0.99), liveness=(0.05,0.20), valence=(0.10,0.50)),
    "Hip-Hop":    dict(tempo=(75,105),  energy=(0.55,0.88), danceability=(0.70,0.95),
                       loudness=(-9,-3),  speechiness=(0.15,0.45), acousticness=(0.05,0.35),
                       instrumentalness=(0.00,0.10), liveness=(0.08,0.25), valence=(0.40,0.80)),
    "Electronic": dict(tempo=(120,145), energy=(0.70,0.98), danceability=(0.65,0.90),
                       loudness=(-7,-2),  speechiness=(0.03,0.08), acousticness=(0.01,0.15),
                       instrumentalness=(0.50,0.99), liveness=(0.06,0.20), valence=(0.40,0.80)),
    "Country":    dict(tempo=(85,130),  energy=(0.40,0.75), danceability=(0.45,0.72),
                       loudness=(-12,-5), speechiness=(0.03,0.08), acousticness=(0.30,0.80),
                       instrumentalness=(0.00,0.15), liveness=(0.08,0.35), valence=(0.40,0.80)),
    "R&B":        dict(tempo=(65,100),  energy=(0.45,0.80), danceability=(0.65,0.90),
                       loudness=(-10,-4), speechiness=(0.05,0.20), acousticness=(0.10,0.50),
                       instrumentalness=(0.00,0.08), liveness=(0.08,0.28), valence=(0.35,0.80)),
}

N_PER_GENRE = 100
rows = []
for genre, params in GENRES.items():
    for _ in range(N_PER_GENRE):
        row = {"genre": genre}
        for feat, (lo, hi) in params.items():
            row[feat] = round(np.random.uniform(lo, hi), 4 if feat != "tempo" else 1)
        rows.append(row)

df = pd.DataFrame(rows).sample(frac=1, random_state=42).reset_index(drop=True)
out_path = os.path.join(BASE_DIR, "music_genres.csv")
df.to_csv(out_path, index=False)
print(f"Dataset saved: {out_path}  ({len(df)} rows, {df['genre'].nunique()} genres)")

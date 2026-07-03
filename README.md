# Music Genre Classifier – Internship Project

## Internship Details
* **Intern ID:** CITS3192
* **Full Name:** Mayank Kushwah
* **No. of Weeks:** 4


## 📋 Project Overview

This project classifies music tracks into **8 genres** using **Machine Learning** on audio features. It uses a **Random Forest** classifier trained on features like tempo, energy, danceability, acousticness, and more — inspired by the Spotify Audio Features API and the GTZAN dataset.

**Genres:** Pop, Rock, Jazz, Classical, Hip-Hop, Electronic, Country, R&B

---

## 📁 Project Structure

```
music-genre-classifier/
├── graphs/
│   ├── genre_distribution.png
│   ├── feature_correlation.png
│   ├── confusion_matrix.png
│   └── feature_importance.png
├── screenshots/
│   ├── dataset_loaded.png
│   ├── graph_output.png
│   ├── model_performance.png
│   ├── prediction_output.png
│   └── training_testing_data.png
├── music_genre_classifier.py
├── music_genres.csv
├── README.md
├── report.docx
└── report.pdf
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.x | Programming Language |
| Pandas | Data Loading & Manipulation |
| NumPy | Numerical Computations |
| Scikit-learn | Random Forest, Metrics, Scaler |
| Matplotlib | Visualizations |
| Seaborn | Heatmap / Confusion Matrix |

---

## 🔄 Workflow

```
Dataset Loading (800 tracks, 8 genres)
     ↓
Exploratory Data Analysis
     ↓
Feature Correlation Analysis
     ↓
StandardScaler Normalization
     ↓
Train / Test Split (80% / 20%)
     ↓
Random Forest Training (200 trees)
     ↓
Evaluation (Accuracy, F1, Confusion Matrix)
     ↓
Feature Importance Analysis
     ↓
Sample Genre Predictions
```

---

## 🎵 Audio Features

| Feature | Description |
|---|---|
| `tempo` | Speed of the track in BPM |
| `energy` | Intensity and activity level (0–1) |
| `danceability` | How suitable for dancing (0–1) |
| `loudness` | Overall loudness in dB |
| `speechiness` | Presence of spoken words (0–1) |
| `acousticness` | Acoustic vs. electric (0–1) |
| `instrumentalness` | Absence of vocals (0–1) |
| `liveness` | Presence of live audience (0–1) |
| `valence` | Musical positiveness (0–1) |

---

## ⚙️ Installation & Setup

```bash
pip install pandas numpy scikit-learn matplotlib seaborn python-docx reportlab
```

---

## ▶️ How to Run

```bash
# Step 1: Generate dataset
python create_dataset.py

# Step 2: Run classifier (generates graphs + screenshots)
python music_genre_classifier.py

# Step 3: Generate reports
python generate_report.py
```

---

## 📊 Model Results

| Metric | Score |
|---|---|
| Accuracy | ~95%+ |
| Macro F1-Score | ~95%+ |
| Top Feature | Acousticness / Instrumentalness |

---

## 👤 Author

**Internship Project**  
Department of Computer Science / Artificial Intelligence  
Year: 2026

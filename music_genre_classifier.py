# ============================================================
#  Music Genre Classifier - Internship Project
#  Author  : [Your Name]
#  Date    : 2026
#  Dataset : music_genres.csv
# ============================================================

import os
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import (
    accuracy_score, classification_report,
    confusion_matrix
)

warnings.filterwarnings("ignore")

# ── Paths ────────────────────────────────────────────────────
BASE_DIR     = os.path.dirname(os.path.abspath(__file__))
GRAPHS_DIR   = os.path.join(BASE_DIR, "graphs")
SCREENS_DIR  = os.path.join(BASE_DIR, "screenshots")
DATASET_PATH = os.path.join(BASE_DIR, "music_genres.csv")

os.makedirs(GRAPHS_DIR,  exist_ok=True)
os.makedirs(SCREENS_DIR, exist_ok=True)

def save_fig(path, dpi=150):
    plt.tight_layout()
    plt.savefig(path, dpi=dpi)
    plt.close()
    print(f"  [saved] {os.path.relpath(path, BASE_DIR)}")

GENRE_COLORS = {
    "Pop":        "#E91E63",
    "Rock":       "#9C27B0",
    "Jazz":       "#2196F3",
    "Classical":  "#4CAF50",
    "Hip-Hop":    "#FF9800",
    "Electronic": "#00BCD4",
    "Country":    "#795548",
    "R&B":        "#F44336",
}
COLOR_LIST = list(GENRE_COLORS.values())

# ════════════════════════════════════════════════════════════
# STEP 1 – Load Dataset
# ════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("  STEP 1: Loading Dataset")
print("="*60)

df = pd.read_csv(DATASET_PATH)
print(df.head(10).to_string())
print(f"\nShape   : {df.shape}")
print(f"Columns : {list(df.columns)}")
print(f"Genres  : {df['genre'].unique().tolist()}")
print(f"\nMissing values:\n{df.isnull().sum()}")

# Screenshot 1 – dataset_loaded
fig, ax = plt.subplots(figsize=(14, 4))
ax.axis("off")
tbl = ax.table(
    cellText  = df.head(8).values,
    colLabels = df.columns,
    cellLoc   = "center",
    loc       = "center"
)
tbl.auto_set_font_size(False)
tbl.set_fontsize(8)
tbl.scale(1.2, 1.7)
plt.title("Dataset Loaded – First 8 Rows", fontsize=13, fontweight="bold", pad=14)
save_fig(os.path.join(SCREENS_DIR, "dataset_loaded.png"))

# ════════════════════════════════════════════════════════════
# STEP 2 – Exploratory Data Analysis
# ════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("  STEP 2: Exploratory Data Analysis")
print("="*60)

genre_counts = df["genre"].value_counts()
print(f"\nGenre Distribution:\n{genre_counts.to_string()}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Bar chart – genre distribution
bars = axes[0].bar(genre_counts.index, genre_counts.values,
                   color=COLOR_LIST[:len(genre_counts)],
                   edgecolor="black", width=0.6)
axes[0].set_title("Genre Distribution", fontsize=13, fontweight="bold")
axes[0].set_xlabel("Genre", fontsize=11)
axes[0].set_ylabel("Number of Tracks", fontsize=11)
axes[0].tick_params(axis="x", rotation=30)
for bar in bars:
    axes[0].text(bar.get_x() + bar.get_width()/2,
                 bar.get_height() + 0.5,
                 str(int(bar.get_height())),
                 ha="center", fontweight="bold", fontsize=10)

# Box plot – tempo by genre
genres_sorted = genre_counts.index.tolist()
data_tempo = [df[df["genre"] == g]["tempo"].values for g in genres_sorted]
bp = axes[1].boxplot(data_tempo, patch_artist=True, notch=False)
for patch, color in zip(bp["boxes"], COLOR_LIST[:len(genres_sorted)]):
    patch.set_facecolor(color)
    patch.set_alpha(0.75)
axes[1].set_xticklabels(genres_sorted, rotation=30, fontsize=9)
axes[1].set_title("Tempo Distribution by Genre", fontsize=13, fontweight="bold")
axes[1].set_xlabel("Genre", fontsize=11)
axes[1].set_ylabel("Tempo (BPM)", fontsize=11)

save_fig(os.path.join(GRAPHS_DIR, "genre_distribution.png"))

import shutil
shutil.copy(
    os.path.join(GRAPHS_DIR, "genre_distribution.png"),
    os.path.join(SCREENS_DIR, "graph_output.png")
)
print("  [saved] screenshots/graph_output.png")

# ════════════════════════════════════════════════════════════
# STEP 3 – Feature Correlation Heatmap
# ════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("  STEP 3: Feature Correlation Heatmap")
print("="*60)

feature_cols = ["tempo", "energy", "danceability", "loudness",
                "speechiness", "acousticness", "instrumentalness",
                "liveness", "valence"]

fig, ax = plt.subplots(figsize=(10, 8))
corr = df[feature_cols].corr()
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm",
            square=True, linewidths=0.5, ax=ax,
            cbar_kws={"shrink": 0.8})
ax.set_title("Feature Correlation Heatmap", fontsize=14, fontweight="bold")
save_fig(os.path.join(GRAPHS_DIR, "feature_correlation.png"))

# ════════════════════════════════════════════════════════════
# STEP 4 – Preprocessing
# ════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("  STEP 4: Preprocessing")
print("="*60)

le = LabelEncoder()
df["genre_encoded"] = le.fit_transform(df["genre"])

X = df[feature_cols]
y = df["genre_encoded"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print(f"Features used : {feature_cols}")
print(f"Classes       : {list(le.classes_)}")

# ════════════════════════════════════════════════════════════
# STEP 5 – Train / Test Split
# ════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("  STEP 5: Train / Test Split")
print("="*60)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)
print(f"Training samples : {X_train.shape[0]}")
print(f"Testing  samples : {X_test.shape[0]}")

# Screenshot – training_testing_data
fig, ax = plt.subplots(figsize=(7, 5))
bars_split = ax.bar(["Training Set", "Testing Set"],
                    [X_train.shape[0], X_test.shape[0]],
                    color=["#3F51B5", "#FF5722"],
                    edgecolor="black", width=0.45)
ax.set_title("Train / Test Split", fontsize=14, fontweight="bold")
ax.set_ylabel("Number of Samples", fontsize=12)
for b in bars_split:
    ax.text(b.get_x() + b.get_width()/2,
            b.get_height() + 1,
            str(int(b.get_height())),
            ha="center", fontweight="bold", fontsize=12)
save_fig(os.path.join(SCREENS_DIR, "training_testing_data.png"))

# ════════════════════════════════════════════════════════════
# STEP 6 – Model Training
# ════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("  STEP 6: Training Random Forest Classifier")
print("="*60)

model = RandomForestClassifier(n_estimators=200, max_depth=15,
                                random_state=42, n_jobs=-1)
model.fit(X_train, y_train)
print("  Model training complete.")

# ════════════════════════════════════════════════════════════
# STEP 7 – Evaluation
# ════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("  STEP 7: Model Evaluation")
print("="*60)

y_pred   = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"\nAccuracy : {accuracy:.4f}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred,
      target_names=le.classes_))

# Screenshot – model_performance
report_dict = classification_report(
    y_test, y_pred,
    target_names=le.classes_,
    output_dict=True
)
report_df = pd.DataFrame(report_dict).transpose().round(4)

fig, ax = plt.subplots(figsize=(12, 4))
ax.axis("off")
tbl = ax.table(
    cellText  = report_df.values,
    colLabels = report_df.columns,
    rowLabels = report_df.index,
    cellLoc   = "center",
    loc       = "center"
)
tbl.auto_set_font_size(False)
tbl.set_fontsize(9)
tbl.scale(1.3, 1.9)
plt.title(f"Model Performance Report  (Accuracy = {accuracy:.4f})",
          fontsize=13, fontweight="bold", pad=14)
save_fig(os.path.join(SCREENS_DIR, "model_performance.png"))

# ════════════════════════════════════════════════════════════
# STEP 8 – Confusion Matrix
# ════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("  STEP 8: Confusion Matrix")
print("="*60)

cm = confusion_matrix(y_test, y_pred)
fig, ax = plt.subplots(figsize=(9, 7))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
            xticklabels=le.classes_,
            yticklabels=le.classes_,
            linewidths=0.5, ax=ax)
ax.set_xlabel("Predicted Genre", fontsize=12)
ax.set_ylabel("True Genre",      fontsize=12)
ax.set_title("Confusion Matrix – Music Genre Classifier",
             fontsize=14, fontweight="bold")
plt.xticks(rotation=30)
plt.yticks(rotation=0)
save_fig(os.path.join(GRAPHS_DIR, "confusion_matrix.png"))

# ════════════════════════════════════════════════════════════
# STEP 9 – Feature Importance
# ════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("  STEP 9: Feature Importance")
print("="*60)

importances = model.feature_importances_
feat_df = pd.DataFrame({
    "Feature":    feature_cols,
    "Importance": importances
}).sort_values("Importance", ascending=True)

fig, ax = plt.subplots(figsize=(9, 6))
colors_feat = plt.cm.RdYlGn(np.linspace(0.2, 0.9, len(feat_df)))
bars_feat = ax.barh(feat_df["Feature"], feat_df["Importance"],
                    color=colors_feat, edgecolor="black")
ax.set_title("Feature Importance – Random Forest",
             fontsize=14, fontweight="bold")
ax.set_xlabel("Importance Score", fontsize=12)
for bar in bars_feat:
    ax.text(bar.get_width() + 0.001,
            bar.get_y() + bar.get_height()/2,
            f"{bar.get_width():.3f}",
            va="center", fontsize=9)
save_fig(os.path.join(GRAPHS_DIR, "feature_importance.png"))

# ════════════════════════════════════════════════════════════
# STEP 10 – Sample Predictions
# ════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("  STEP 10: Sample Predictions")
print("="*60)

sample_data = pd.DataFrame({
    "tempo":            [128, 85,  172, 60,  95,  140, 110, 75 ],
    "energy":           [0.85,0.72,0.90,0.20,0.65,0.88,0.55,0.60],
    "danceability":     [0.80,0.50,0.70,0.30,0.75,0.82,0.45,0.70],
    "loudness":         [-4.5,-7.2,-5.1,-18.0,-8.5,-4.0,-10.2,-6.8],
    "speechiness":      [0.08,0.05,0.18,0.03,0.25,0.06,0.04,0.15],
    "acousticness":     [0.10,0.30,0.05,0.85,0.15,0.04,0.60,0.20],
    "instrumentalness": [0.00,0.10,0.00,0.80,0.05,0.50,0.02,0.00],
    "liveness":         [0.12,0.20,0.30,0.10,0.18,0.15,0.22,0.25],
    "valence":          [0.75,0.55,0.60,0.35,0.70,0.80,0.45,0.65],
})

sample_scaled = scaler.transform(sample_data)
sample_pred   = model.predict(sample_scaled)
sample_proba  = model.predict_proba(sample_scaled).max(axis=1)
sample_genres = le.inverse_transform(sample_pred)

results_df = pd.DataFrame({
    "Tempo":           sample_data["tempo"].values,
    "Energy":          sample_data["energy"].values,
    "Danceability":    sample_data["danceability"].values,
    "Predicted Genre": sample_genres,
    "Confidence":      [f"{p:.2%}" for p in sample_proba],
})
print(results_df.to_string(index=False))

# Screenshot – prediction_output
fig, ax = plt.subplots(figsize=(13, 4))
ax.axis("off")
tbl = ax.table(
    cellText  = results_df.values,
    colLabels = results_df.columns,
    cellLoc   = "center",
    loc       = "center"
)
tbl.auto_set_font_size(False)
tbl.set_fontsize(9)
tbl.scale(1.2, 1.9)

genre_color_map = {
    "Pop":        "#FFEDF3",
    "Rock":       "#F3E8FF",
    "Jazz":       "#E3F2FD",
    "Classical":  "#E8F5E9",
    "Hip-Hop":    "#FFF3E0",
    "Electronic": "#E0F7FA",
    "Country":    "#EFEBE9",
    "R&B":        "#FFEBEE",
}
for i, genre in enumerate(sample_genres):
    colour = genre_color_map.get(genre, "#FFFFFF")
    for j in range(len(results_df.columns)):
        tbl[i+1, j].set_facecolor(colour)

plt.title("Sample Prediction Output", fontsize=13, fontweight="bold", pad=14)
save_fig(os.path.join(SCREENS_DIR, "prediction_output.png"))

# ════════════════════════════════════════════════════════════
# SUMMARY
# ════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("  PROJECT SUMMARY")
print("="*60)
print(f"  Dataset shape      : {df.shape}")
print(f"  Number of Genres   : {df['genre'].nunique()}")
print(f"  Training samples   : {X_train.shape[0]}")
print(f"  Testing  samples   : {X_test.shape[0]}")
print(f"  Model Accuracy     : {accuracy:.4f}")
top_feat = feat_df.iloc[-1]["Feature"]
print(f"  Top Feature        : {top_feat}")
print(f"\n  Graphs saved in    : graphs/")
print(f"  Screenshots saved  : screenshots/")
print("="*60)
print("\n  Music Genre Classifier – Complete!\n")

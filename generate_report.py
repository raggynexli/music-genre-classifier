"""
Generate report.docx and report.pdf for the Music Genre Classifier project.
Run AFTER music_genre_classifier.py has been executed.
"""

import os
from datetime import date

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
GRAPHS_DIR  = os.path.join(BASE_DIR, "graphs")
SCREENS_DIR = os.path.join(BASE_DIR, "screenshots")

# ── DOCX ─────────────────────────────────────────────────────
doc = Document()

title = doc.add_heading("Music Genre Classifier", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

sub = doc.add_paragraph("Internship Project Report")
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub.runs[0].font.size = Pt(16)
sub.runs[0].font.color.rgb = RGBColor(0x55, 0x55, 0x55)

date_p = doc.add_paragraph(f"Date: {date.today().strftime('%B %d, %Y')}")
date_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
doc.add_page_break()

doc.add_heading("1. Introduction", level=1)
doc.add_paragraph(
    "Music genre classification is a key task in Music Information Retrieval (MIR). "
    "This project builds a machine learning pipeline to automatically classify music "
    "tracks into 8 genres — Pop, Rock, Jazz, Classical, Hip-Hop, Electronic, Country, "
    "and R&B — based on audio features such as tempo, energy, danceability, and more."
)

doc.add_heading("2. Objectives", level=1)
for obj in [
    "Load and explore the music_genres.csv dataset (800 tracks, 8 genres).",
    "Perform exploratory data analysis including genre distribution and tempo analysis.",
    "Preprocess features using StandardScaler normalization.",
    "Train a Random Forest classifier on the audio features.",
    "Evaluate with Accuracy, Precision, Recall, F1-Score metrics.",
    "Visualize Confusion Matrix and Feature Importance.",
    "Predict genres on new unseen audio feature samples.",
]:
    doc.add_paragraph(obj, style="List Bullet")

doc.add_heading("3. Dataset", level=1)
doc.add_paragraph(
    "The dataset contains 800 music tracks (100 per genre) with 9 audio features "
    "inspired by the Spotify Audio Features API and GTZAN dataset. "
    "Features include: tempo, energy, danceability, loudness, speechiness, "
    "acousticness, instrumentalness, liveness, and valence."
)
img = os.path.join(SCREENS_DIR, "dataset_loaded.png")
if os.path.exists(img):
    doc.add_picture(img, width=Inches(5.8))
    p = doc.add_paragraph("Figure 1: Dataset – First 8 Rows")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.italic = True

doc.add_heading("4. Exploratory Data Analysis", level=1)
doc.add_paragraph(
    "Genre distribution is perfectly balanced (100 tracks each). "
    "Tempo varies significantly across genres — Electronic and Rock "
    "tend to be faster, while R&B and Jazz are slower."
)
img = os.path.join(GRAPHS_DIR, "genre_distribution.png")
if os.path.exists(img):
    doc.add_picture(img, width=Inches(5.8))
    p = doc.add_paragraph("Figure 2: Genre Distribution & Tempo by Genre")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.italic = True

doc.add_heading("5. Feature Correlation", level=1)
doc.add_paragraph(
    "The correlation heatmap reveals that energy and loudness are strongly "
    "correlated, while acousticness and energy are inversely related."
)
img = os.path.join(GRAPHS_DIR, "feature_correlation.png")
if os.path.exists(img):
    doc.add_picture(img, width=Inches(5.0))
    p = doc.add_paragraph("Figure 3: Feature Correlation Heatmap")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.italic = True

doc.add_heading("6. Train / Test Split", level=1)
doc.add_paragraph("The dataset was split 80/20 with stratified sampling.")
img = os.path.join(SCREENS_DIR, "training_testing_data.png")
if os.path.exists(img):
    doc.add_picture(img, width=Inches(4.2))
    p = doc.add_paragraph("Figure 4: Training vs Testing Sample Count")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.italic = True

doc.add_heading("7. Model Performance", level=1)
doc.add_paragraph(
    "The Random Forest classifier achieved high accuracy across all 8 genres."
)
img = os.path.join(SCREENS_DIR, "model_performance.png")
if os.path.exists(img):
    doc.add_picture(img, width=Inches(5.8))
    p = doc.add_paragraph("Figure 5: Classification Report")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.italic = True

doc.add_heading("8. Confusion Matrix", level=1)
img = os.path.join(GRAPHS_DIR, "confusion_matrix.png")
if os.path.exists(img):
    doc.add_picture(img, width=Inches(5.0))
    p = doc.add_paragraph("Figure 6: Confusion Matrix")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.italic = True

doc.add_heading("9. Feature Importance", level=1)
doc.add_paragraph(
    "The most important features identified by the Random Forest are "
    "acousticness, instrumentalness, and energy — confirming their "
    "strong discriminative power between genres."
)
img = os.path.join(GRAPHS_DIR, "feature_importance.png")
if os.path.exists(img):
    doc.add_picture(img, width=Inches(5.0))
    p = doc.add_paragraph("Figure 7: Feature Importance")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.italic = True

doc.add_heading("10. Sample Predictions", level=1)
img = os.path.join(SCREENS_DIR, "prediction_output.png")
if os.path.exists(img):
    doc.add_picture(img, width=Inches(5.8))
    p = doc.add_paragraph("Figure 8: Sample Prediction Output")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.italic = True

doc.add_heading("11. Conclusion", level=1)
doc.add_paragraph(
    "This project successfully built a multi-class music genre classifier using "
    "Random Forest with audio features. The model demonstrated strong performance "
    "across all 8 genres. Future work could incorporate deep learning on raw audio "
    "spectrograms (CNNs) or use MFCC features for higher accuracy."
)

docx_path = os.path.join(BASE_DIR, "report.docx")
doc.save(docx_path)
print("[saved] report.docx")

# ── PDF ──────────────────────────────────────────────────────
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Image as RLImage, PageBreak, HRFlowable
)
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY

pdf_path = os.path.join(BASE_DIR, "report.pdf")
doc_pdf  = SimpleDocTemplate(pdf_path, pagesize=A4,
                              leftMargin=60, rightMargin=60,
                              topMargin=60, bottomMargin=60)

styles   = getSampleStyleSheet()
s_title  = ParagraphStyle("T",  parent=styles["Title"],
                           fontSize=26, textColor=colors.HexColor("#1b5e20"),
                           spaceAfter=8)
s_sub    = ParagraphStyle("S",  parent=styles["Normal"],
                           fontSize=13, textColor=colors.HexColor("#555"),
                           alignment=TA_CENTER, spaceAfter=6)
s_h1     = ParagraphStyle("H1", parent=styles["Heading1"],
                           fontSize=14, textColor=colors.HexColor("#2e7d32"),
                           spaceBefore=14, spaceAfter=6)
s_body   = ParagraphStyle("B",  parent=styles["Normal"],
                           fontSize=10.5, leading=16, alignment=TA_JUSTIFY)
s_cap    = ParagraphStyle("C",  parent=styles["Normal"],
                           fontSize=9, textColor=colors.grey,
                           alignment=TA_CENTER, spaceAfter=10)

def img_flow(path, w=4.8*inch):
    if os.path.exists(path):
        return RLImage(path, width=w, height=w*0.65)
    return Spacer(1, 12)

story = []
story.append(Spacer(1, 60))
story.append(Paragraph("Music Genre Classifier", s_title))
story.append(Paragraph("Internship Project Report", s_sub))
story.append(Paragraph(f"Date: {date.today().strftime('%B %d, %Y')}", s_sub))
story.append(Spacer(1, 30))
story.append(HRFlowable(width="80%", thickness=2,
                         color=colors.HexColor("#2e7d32")))
story.append(PageBreak())

sections = [
    ("1. Introduction",
     "Music genre classification is a key task in Music Information Retrieval (MIR). "
     "This project builds a Random Forest pipeline to classify music tracks into 8 genres "
     "based on audio features such as tempo, energy, danceability, and acousticness.",
     None, None),
    ("2. Dataset",
     "800 tracks across 8 balanced genres with 9 audio features per track.",
     os.path.join(SCREENS_DIR, "dataset_loaded.png"), "Figure 1: Dataset – First 8 Rows"),
    ("3. Exploratory Data Analysis",
     "Genre distribution is perfectly balanced. Tempo and energy vary significantly across genres.",
     os.path.join(GRAPHS_DIR, "genre_distribution.png"),
     "Figure 2: Genre Distribution & Tempo by Genre"),
    ("4. Feature Correlation",
     "Energy and loudness are strongly correlated. Acousticness and energy are inversely related.",
     os.path.join(GRAPHS_DIR, "feature_correlation.png"),
     "Figure 3: Feature Correlation Heatmap"),
    ("5. Train / Test Split",
     "80/20 stratified split — 640 training, 160 testing samples.",
     os.path.join(SCREENS_DIR, "training_testing_data.png"),
     "Figure 4: Training vs Testing Sample Count"),
    ("6. Model Performance",
     "The Random Forest classifier achieved strong accuracy across all 8 genres.",
     os.path.join(SCREENS_DIR, "model_performance.png"),
     "Figure 5: Classification Report"),
    ("7. Confusion Matrix",
     "The confusion matrix shows correct and incorrect predictions per genre.",
     os.path.join(GRAPHS_DIR, "confusion_matrix.png"),
     "Figure 6: Confusion Matrix"),
    ("8. Feature Importance",
     "Acousticness, instrumentalness, and energy are the top discriminating features.",
     os.path.join(GRAPHS_DIR, "feature_importance.png"),
     "Figure 7: Feature Importance"),
    ("9. Sample Predictions",
     "Genre predictions on 8 unseen audio feature samples with confidence scores.",
     os.path.join(SCREENS_DIR, "prediction_output.png"),
     "Figure 8: Sample Prediction Output"),
    ("10. Conclusion",
     "This project successfully built a multi-class music genre classifier. "
     "Future work could use deep learning on raw spectrograms or MFCC features.",
     None, None),
]

for heading, body, img_path, caption in sections:
    story.append(Paragraph(heading, s_h1))
    story.append(Paragraph(body, s_body))
    story.append(Spacer(1, 8))
    if img_path:
        story.append(img_flow(img_path))
        if caption:
            story.append(Paragraph(caption, s_cap))
    story.append(Spacer(1, 12))

doc_pdf.build(story)
print("[saved] report.pdf")
print("\nAll report files generated successfully!")

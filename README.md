# Sai_Sagar-Kotra-mood2emoji

Simple kid-safe Mood→Emoji web app built with Streamlit and TextBlob. Designed for ages 12–16.

## What it does
- Takes a short sentence as input.
- Returns a kid-friendly emoji (😀 😐 😞) and a one-line explanation (e.g., "Sounds happy!").
- Neutral fallback for unknown or inappropriate text.
- Teacher Mode shows a simple diagram and polarity/subjectivity values for teaching purposes.
- Filters basic bad words to keep responses age-appropriate.

## Setup & Run (local)
1. Create a Python 3.9+ virtual environment and activate it.
```bash
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. (Optional) If TextBlob needs corpora, run:
```bash
python -m textblob.download_corpora
```
4. Run the app:
```bash
streamlit run app.py
```
App will open at `http://localhost:8501` by default.


## Files in this repo
- `app.py` — Streamlit app
- `requirements.txt` — dependencies
- `README.md` — this file
- `QUESTIONS.md` — Some questions

## Submission
- Repo name: `Sai_Sagar-Kotra-mood2emoji`

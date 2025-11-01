import streamlit as st
from textblob import TextBlob

# Simple kid-safe mood2emoji app
BANNED_WORDS = {"idiot","stupid","kill","hate","sex","damn","bastard","asshole"}  # simple list; extend as required
MAX_LEN = 300 # max length of input sentence

def contains_bad_word(text):
    text_l = text.lower()
    for w in BANNED_WORDS:
        if w in text_l.split():
            return True, w
    return False, None

def analyze_mood(text):
    if not text or len(text.strip())==0:
        return "😐", "Please type a short sentence."
    if len(text) > MAX_LEN:
        return "😐", "Sentence too long — keep it short (under 300 chars)."
    bad, w = contains_bad_word(text)
    if bad:
        return "😐", "Contains inappropriate language — please rephrase."
    # Sentiment analysis with TextBlob polarity
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity 
    # Map polarity to kid-friendly emoji with thresholds
    if polarity > 0.25:
        return "😀", "Sounds happy!"
    elif polarity < -0.25:
        return "😞", "Sounds sad."
    else:
        return "😐", " Neutral/ Unknown/ needs help!"

st.set_page_config(page_title="Mood2Emoji — Kid-safe Mood Detector", layout="centered")
st.title("Mood2Emoji — Kid-safe Mood Detector")
st.write("Enter a short sentence and the app will give a kid-friendly emoji and a one-line explanation. Designed for ages 12–16.")

with st.form("input_form"):
    sentence = st.text_input("Type a short sentence (one line):", placeholder="e.g., I aced my test today!")
    teacher = st.checkbox("Teacher Mode (show simple diagram)")
    submitted = st.form_submit_button("Detect Mood")

if submitted:
    emoji, explanation = analyze_mood(sentence)
    st.markdown(f"### {emoji}  {explanation}")
    # show polarity and subjectivity in teacher mode
    if teacher:
        blob = TextBlob(sentence)
        st.write(f"Polarity: {blob.sentiment.polarity:.2f} — Subjectivity: {blob.sentiment.subjectivity:.2f}")
else:
    st.info("Type a sentence and press **Detect Mood**.")
# --- Teacher Mode ---
if teacher:
    st.subheader("How the App Works (Teacher Mode)")
    st.write("""
    This diagram shows the simple flow of how Mood2Emoji processes text:
    Input →  Clean & Check →  Analyze Mood →  Emoji Output
    """)

    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(8, 3))
    ax.axis("off")

    # Draw boxes for each step
    box_props = dict(boxstyle="round,pad=0.5", facecolor="white", edgecolor="black")
    ax.text(0.5, 0.9, "1 Input\n(Student sentence)", fontsize=9, ha="center", bbox=box_props)
    ax.text(0.5, 0.7, "2 Clean & Check\n(Filter bad words,limit length)", fontsize=9, ha="center", bbox=box_props)
    ax.text(0.5, 0.5, "3 Analyze Mood\n(TextBlob polarity)", fontsize=9, ha="center", bbox=box_props)
    ax.text(0.5, 0.3, "4 Output\n(Emoji + Message)", fontsize=9, ha="center", bbox=box_props)

    # Draw arrows between boxes
    arrow_args = dict(arrowstyle="->", lw=1.5)
    ax.annotate("", xy=(0.5, 0.80), xytext=(0.5, 0.86), arrowprops=arrow_args)
    ax.annotate("", xy=(0.5, 0.60), xytext=(0.5, 0.66), arrowprops=arrow_args)
    ax.annotate("", xy=(0.5, 0.40), xytext=(0.5, 0.46), arrowprops=arrow_args)

    st.pyplot(fig)

    st.info("Students can visualize how text travels through each stage before producing an emoji.")

  
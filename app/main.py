import io
import streamlit as st
import pypdf
import random
import os 
import docx 
import reportlab
from generator import generate_flashcards
from parser import extract_text_from_pdf
st.title("education content generator")
from pypdf import PdfReader
from utils import clean_text
import json
from datetime import datetime
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak

try:
    from gtts import gTTS
except ImportError:
    gTTS = None

# -------------------------
# PDF TEXT EXTRACTION
# -------------------------
import random

def generate_quiz(text):
    sentences = [s.strip() for s in text.split(".") if " is " in s and len(s) > 20]
    quiz = []

    for s in sentences[:5]:
        parts = s.split(" is ")
        if len(parts) < 2:
            continue

        question = f"What is {parts[0]}?"
        correct = parts[1].strip()

        options = [
            correct,
            "A type of software",
            "A hardware device",
            "An unrelated concept"
        ]

        random.shuffle(options)

        quiz.append({
            "question": question,
            "options": options,
            "answer": correct
        })

    return quiz

st.header("📄 AI Quiz Generator")
pdf_file = st.file_uploader("Upload PDF,.txt, or .docx for Quiz", type=["pdf", "txt", "docx"], key="quiz")
questions = []
user_answers = []
score = 0

if pdf_file is not None:
    text = extract_text_from_pdf(pdf_file)
    quiz = generate_quiz(text)
    questions = quiz

    for i, q in enumerate(questions):
        user_answer = st.radio(f"Q{i+1}: {q['question']}", q['options'], key=f"answer_{i}")
        user_answers.append(user_answer)

# ✅ SUBMIT BUTTON (IMPORTANT INDENTATION)
if st.button("✅ Submit Quiz"):
    st.subheader("📊 Quiz Results")

    for i, q in enumerate(questions):
        if user_answers[i] == q["answer"]:
            score += 1
            st.success(f"Q{i+1}: Correct ✅")
        else:
            st.error(f"Q{i+1}: Wrong ❌")
            st.write(f"Correct Answer: **{q['answer']}**")

    st.markdown("---")
    st.subheader("🏆 Final Score")
    st.write(f"Your Score: **{score} / {len(questions)}**")

    percentage = (score / len(questions)) * 100
    st.write(f"Percentage: **{percentage:.2f}%**")

    if percentage >= 60:
        st.success("🎉 Passed!")
    else:
        st.warning("❗ Try Again")
# --------FLASHCARD SECTION---------

st.header("📚 Flashcard Generator")

flashcard_file = st.file_uploader(
    "Upload PDF / TXT / DOCX for Flashcards",
    type=["pdf", "txt", "docx"],
    key="flashcard_uploader"
)

if st.button("Generate Flashcards"):
    if flashcard_file is None:
        st.error("Please upload a file to generate flashcards")
    else:
        flash_text = extract_text_from_pdf(flashcard_file)
        flashcards = generate_flashcards(flash_text)

        st.success("Flashcards Generated!")
        for i, card in enumerate(flashcards, 1):
            with st.expander(f"Flashcard {i}"):
                st.write("**Q:**", card["question"])
                st.write("**A:**", card["answer"])
# -------- AUDIO SECTION --------
st.header("🔊 Audio Summary")

audio_file_input = st.file_uploader(
    "Upload PDF, txt, or docx for Audio",
    type=["pdf", "txt", "docx"],
    key="audio_upload"
)
if st.button("Generate Audio"):
    if audio_file_input is None:
        st.error("Please upload a file to generate audio")
    else:
        extracted_text = extract_text_from_pdf(audio_file_input)
        if extracted_text.strip() == "":
            st.error("No text found to generate audio")
        else:
            tts = gTTS(text=extracted_text, lang="en")
            
            audio_bytes = io.BytesIO()
            tts.write_to_fp(audio_bytes)
            audio_bytes.seek(0)

        st.success("Audio generated successfully")
        st.audio(audio_bytes, format="audio/mp3")
        def generate_full_pdf():
            doc = SimpleDocTemplate( pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    # =========================
    # TITLE
    # =========================
    story.append(Paragraph("<b>AI Learning Material</b>", styles["Title"]))
    story.append(Spacer(1, 20))

    # =========================
    # QUIZ SECTION
    # =========================
    story.append(Paragraph("<b>🧠 Quiz</b>", styles["Heading1"]))
    story.append(Spacer(1, 10))

    questions = st.session_state.get("questions", [])

    for i, q in enumerate(questions, start=1):
        story.append(Paragraph(f"<b>Q{i}: {q['question']}</b>", styles["Normal"]))
        for opt in q["options"]:
            story.append(Paragraph(f"- {opt}", styles["Normal"]))
        story.append(Paragraph(f"<b>Correct Answer:</b> {q['answer']}", styles["Italic"]))
        story.append(Spacer(1, 10))

    story.append(PageBreak())

    # =========================
    # FLASHCARDS SECTION
    # =========================
    story.append(Paragraph("<b>📚 Flashcards</b>", styles["Heading1"]))
    story.append(Spacer(1, 10))

    flashcards = st.session_state.get("flashcards", [])

    for i, card in enumerate(flashcards, start=1):
        story.append(Paragraph(f"<b>Q{i}: {card['question']}</b>", styles["Normal"]))
        story.append(Paragraph(f"A: {card['answer']}", styles["Normal"]))
        story.append(Spacer(1, 10))

    story.append(PageBreak())

    
from http import client
import sys
import os
import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from app.main import extract_text_from_pdf, generate_ai_mcq
from quiz_generator import generate_quiz
from generator import generate_flashcards
from document_loader import load_pdf
from audio import generate_audio_summary

st.title("AI Quiz Generator")
total, avg = get_stats()

st.metric("Quizzes Taken", total or 0)
st.metric("Average Score", round(avg or 0, 2))

st.session_state.setdefault("quiz_data", None)
if "quiz" not in st.session_state:
    st.session_state.quiz = []
if "score" not in st.session_state:
    st.session_state.score = 0

uploaded_file = st.file_uploader("Upload a file", type=["pdf", "txt"])
text = ""
quiz = []

if uploaded_file is not None:
    if uploaded_file.type == "application/pdf":
        text = load_pdf(uploaded_file)
    elif uploaded_file.type == "text/plain":
        text = uploaded_file.read().decode("utf-8")

# 👉 GENERATE QUIZ
if st.button("Generate Quiz"):
    if text:
        quiz = generate_quiz(text)

text = extract_text_from_pdf(uploaded_file)
from document_loader import extract_text

uploaded_file = st.file_uploader("Upload file", type=["pdf", "txt", "docx"])

text = ""
if uploaded_file:
    text = extract_text(uploaded_file)
    st.success("File processed successfully ✅")

quiz = generate_ai_mcq(text)

for i, q in enumerate(quiz):
    st.subheader(f"Q{i+1}: {q['question']}")

    selected = st.radio(
        "Choose answer:",
        q["options"],
        key=i
    )

    if selected == q["answer"]:
        st.success("Correct!")
    else:
        st.error(f"Correct answer: {q['answer']}")
from parser import parse_quiz
from progress_tracker import get_stats, save_score

difficulty = st.selectbox("Select Difficulty", ["Easy", "Medium", "Hard"])

if st.button("Generate Quiz"):
    quiz_text = generate_quiz(text, difficulty, client)
st.write("RAW OUTPUT:", quiz_text)  # Debugging line
quiz_data = parse_quiz(quiz_text)
    
if quiz_data:
    st.session_state.quiz = quiz_data

if st.session_state.quiz:
    score = 0

    for i, q in enumerate(st.session_state.quiz_data):

        st.subheader(q.get("question", "No question"))

        selected = st.radio(
            f"Select answer {i}",
            q.get("options", []),
            key=f"q_{i}"
        )

        if selected == q.get("answer"):
            score += 1

    if st.button("Submit Quiz"):
        st.success(f"Score: {score}/{len(st.session_state.quiz_data)}")
else:
    st.session_state.quiz_data = quiz_data
   
    from progress_tracker import save_score

if st.button("Submit Quiz"):
    score = st.session_state.get("score", 0)
    save_score(score)
    st.success(f"Score: {score}/{len(st.session_state.quiz)}")
    from progress_tracker import save_score

if st.button("Submit Quiz"):
    save_score(score)
    st.success(f"Score: {score}/{len(st.session_state.quiz_data)}")
st.download_button(
    "Download Quiz",
    quiz_text,
    file_name="quiz.txt"
)
# 👉 GENERATE FLASHCARDS
if st.button("Generate Flashcards"):
    if text:
        flashcards = generate_flashcards(text)
        for card in flashcards:
            with st.expander(f"❓ {card['question']}"):
                st.markdown(f"**Answer:** {card['answer']}")
    else:
        st.warning("Please upload a file or enter text")

if st.button("Generate Flashcards"):
    flashcards = generate_flashcards(text, client)
    st.write(flashcards)
# 👉 GENERATE AUDIO SUMMARY
if st.button("Generate Audio"):

    if not uploaded_file:
        st.warning("Please upload a file first")

    else:
        text = extract_text(uploaded_file)

        st.write("DEBUG:", text[:200])  # remove later

        with st.spinner("Generating audio summary..."):

            audio_file, summary = generate_audio_summary(text)

            st.success("Audio generated successfully!")

            with open(audio_file, "rb") as f:
                audio_bytes = f.read()

            st.audio(audio_bytes, format="audio/mp3")

            st.subheader("Summary")
            st.write(summary)
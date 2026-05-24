import random

from streamlit import text
def generate_quiz(text, num_questions=5):
    sentences = text.split(".")
    sentences = [s.strip() for s in sentences if len(s.strip()) > 40]

    quiz = []

    for i in range(min(num_questions, len(sentences))):
        sentence = sentences[i]
        words = sentence.split()

        # pick meaningful word (not very small)
        valid_words = [w for w in words if len(w) > 4]

        if not valid_words:
            continue

        answer = random.choice(valid_words)
        question_text = sentence.replace(answer, "_____")

        # create options
        options = random.sample(valid_words, min(3, len(valid_words)))
        if answer not in options:
            options.append(answer)

        random.shuffle(options)

        quiz.append({
            "question": question_text,
            "options": options,
            "answer": answer
        })

    return quiz

if __name__ == "__main__":
    sample_text = "Data science is an interdisciplinary field that uses scientific methods to extract knowledge from data. It combines statistics, computer science, and domain expertise."
    
    quiz = generate_quiz(sample_text)

    for q in quiz:
        print(q)

    prompt = f"""
Generate 5 multiple choice questions from the text below.

Return ONLY valid JSON in this exact format:

[
  {{
    "question": "Question here",
    "options": ["Option A", "Option B", "Option C", "Option D"],
    "answer": "Correct option exactly as written above"
  }}
]

Rules:
- Exactly 4 options
- Answer must match one option EXACTLY
- No explanations
- No extra text
- Output must be valid JSON only

Text:
{text}
"""
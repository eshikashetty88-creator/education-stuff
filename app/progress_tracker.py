import json
import os
from streamlit import st

FILE = "progress.json"

def save_progress(score, topic):
    data = load_progress()
    data.append({"score": score, "topic": topic})
    with open(FILE, "w") as f:
        json.dump(data, f)

def load_progress():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)
    if "scores" not in st.session_state:
        st.session_state.scores = []
        st.session_state.scores.append(score)
        st.write("Previous Scores:", st.session_state.scores)
st.line_chart(st.session_state.scores)
import sqlite3

def save_score(score):
    conn = sqlite3.connect("progress.db")
    c = conn.cursor()

    c.execute("CREATE TABLE IF NOT EXISTS scores (score INTEGER)")
    c.execute("INSERT INTO scores VALUES (?)", (score,))

    conn.commit()
    conn.close()
    import sqlite3

def get_stats():
    conn = sqlite3.connect("progress.db")
    c = conn.cursor()

    c.execute("SELECT COUNT(*), AVG(score) FROM scores")
    data = c.fetchone()

    conn.close()
    return data
import sqlite3

def get_stats():
    conn = sqlite3.connect("progress.db")
    c = conn.cursor()

    c.execute("CREATE TABLE IF NOT EXISTS scores (score INTEGER)")
    c.execute("SELECT COUNT(*), AVG(score) FROM scores")

    data = c.fetchone()

    conn.close()
    return data

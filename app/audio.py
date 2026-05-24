from gtts import gTTS
import time

# 🔹 Generate summary
def generate_summary(text):
    sentences = [s.strip() for s in text.split('.') if len(s.strip()) > 40]
    summary = ". ".join(sentences[:5])

    if not summary:
        summary = text[:300]

    return summary


# 🔹 Convert text to speech
def text_to_speech(text, file_path=None):
    if file_path is None:
        file_path = f"summary_{int(time.time())}.mp3"

    tts = gTTS(text)
    tts.save(file_path)

    return file_path


# 🔹 Main function
def generate_audio(text):
    summary = generate_summary(text)
    audio_file = text_to_speech(summary)
    return audio_file, summary
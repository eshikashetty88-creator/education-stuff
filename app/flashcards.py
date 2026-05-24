def generate_flashcards(text, client):
    prompt = f"""
    Create flashcards from this text:
    {text}

    Return ONLY JSON:
    [
      {{
        "question": "...",
        "answer": "..."
      }}
    ]
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
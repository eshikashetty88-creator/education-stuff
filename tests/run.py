from app.quiz_generator import generate_quiz

def main():
    print("AI Quiz Generator Started")
    result = generate_quiz("Sample text")
    print(result)

if __name__ == "__main__":
    main()
questions = [
    {
        "question": "What does CPU stand for?",
        "options": ["Central Process Unit", "Central Processing Unit", "Computer Personal Unit", "Control Processing Unit"],
        "answer": "Central Processing Unit"
    },
    {
        "question": "Which language is known for beginner-friendly programming?",
        "options": ["Python", "Assembly", "Machine Code", "COBOL"],
        "answer": "Python"
    },
    {
        "question": "What is the value of 5 * 6?",
        "options": ["20", "25", "30", "35"],
        "answer": "30"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["String", "Integer", "Boolean", "Float"],
        "answer": "Boolean"
    }
]

def run_quiz():
    score = 0

    for index, item in enumerate(questions, start=1):
        print(f"\nQuestion {index}: {item['question']}")

        for option_number, option in enumerate(item["options"], start=1):
            print(f"{option_number}. {option}")

        choice = int(input("Enter option number: "))
        selected_answer = item["options"][choice - 1]

        if selected_answer == item["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Wrong. Correct answer:", item["answer"])

    print("\nFinal Score:", score, "/", len(questions))

if __name__ == "__main__":
    run_quiz()

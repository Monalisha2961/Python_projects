def display_question(q):
    print("\n" + q["question"])
    for option in q["options"]:
        print(option)

def get_user_answer():
    while True:
        ans = input("Enter your answer (A/B/C/D): ").upper()
        if ans in ["A", "B", "C", "D"]:
            return ans
        else:
            print("Invalid input! Please enter A, B, C or D.")

def show_result(score, total):
    print("\n----- QUIZ COMPLETED -----")
    print(f"Your Score: {score} / {total}")

    percentage = (score / total) * 100

    if percentage == 100:
        print("Excellent! Perfect score!")
    elif percentage >= 70:
        print("Great job!")
    elif percentage >= 50:
        print("Good effort, but keep practicing.")
    else:
        print("You need to improve. Try again!")

questions = [
    {
        "question": "1. What is the capital of India?",
        "options": ["A) Mumbai", "B) Delhi", "C) Kolkata", "D) Hyderabad"],
        "answer": "B"
    },
    {
        "question": "2. Which language is used for web page structure?",
        "options": ["A) HTML", "B) Python", "C) Java", "D) CSS"],
        "answer": "A"
    },
    {
        "question": "3. Which planet is closest to the Sun?",
        "options": ["A) Earth", "B) Venus", "C) Mercury", "D) Mars"],
        "answer": "C"
    },
    {
        "question": "4. Who is known as the Father of Computers?",
        "options": ["A) Alan Turing", "B) Charles Babbage", "C) Bill Gates", "D) Elon Musk"],
        "answer": "B"
    },
    {
        "question": "5. Which data type is used for decimals in Python?",
        "options": ["A) int", "B) str", "C) float", "D) bool"],
        "answer": "C"
    }
]

print("----- WELCOME TO THE PYTHON QUIZ APP -----")
score = 0

for q in questions:
    display_question(q)
    user_ans = get_user_answer()

    if user_ans == q["answer"]:
        print("Correct! ✔")
        score += 1
    else:
        print(f"Wrong! ✘ Correct Answer: {q['answer']}")

show_result(score, len(questions))

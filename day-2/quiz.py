questions = [
    {"question": "What is 2 + 2?", "answer": "4"},
    {"question": "Capital of France?", "answer": "paris"},
    {"question": "Largest planet?", "answer": "jupiter"}
]

score = 0
print("=== QUIZ GAME ===")

for i, q in enumerate(questions, 1):
    print(f"\nQuestion {i}: {q['question']}")
    user_answer = input("Your answer: ").lower().strip()
    
    if user_answer == q["answer"].lower():
        print("Correct! ✓")
        score += 1
    else:
        print(f"Wrong! The answer is: {q['answer']}")

print(f"\nFinal Score: {score}/{len(questions)}")
percentage = (score / len(questions)) * 100
print(f"Percentage: {percentage:.1f}%")

if percentage >= 80:
    print("Excellent! 🌟")
elif percentage >= 60:
    print("Good job! 👍")
else:
    print("Keep practicing! 📚")
questions = [
    {
        "q": "Capital of Uzbekistan?",
        "options": ["Samarkand", "Tashkent", "Bukhara"],
        "correct": 1
    },
    {
        "q": "2 + 2 * 2 = ?",
        "options": ["8", "6", "4"],
        "correct": 1
    },
    {
        "q": "Largest planet?",
        "options": ["Earth", "Mars", "Jupiter"],
        "correct": 2
    },
    {
        "q": "Year Amir Temur was born?",
        "options": ["1336", "1405", "1220"],
        "correct": 0
    }
]
player_answers = [1, 0, 2, 0]

def play(questions, answers):
    score = 0

    for i in range(len(questions)):
        question = questions[i]
        chosen_index = answers[i]
        chosen_answer = question["options"][chosen_index]
        correct_index = question["correct"]

        if chosen_index == correct_index:
            print(f"Q{i + 1}: {question['q']} -> {chosen_answer} ✓")
            score += 1
        else:
            correct_answer = question["options"][correct_index]
            print(f"Q{i + 1}: {question['q']} -> {chosen_answer} ✗ (correct: {correct_answer})")

    percentage = score / len(questions) * 100

    if percentage == 100:
        verdict = "Champion!"
    elif percentage >= 50:
        verdict = "Not bad"
    else:
        verdict = "Read more books"

    print(f"Result: {score}/{len(questions)} ({percentage:.0f}%) - {verdict}")

play(questions, player_answers)

words = {"olma": "apple", "kitob": "book", "quyosh": "sun", "daryo": "river"}
answers = {"olma": "apple", "kitob": "notebook", "quyosh": "sun", "daryo": "sea"}
correct = 0

for uzbek, english in words.items():
    answer = answers[uzbek]
    if answer == english:
        print(f"{uzbek} -> {answer} ✓")
        correct += 1
    else:
        print(f"{uzbek} -> {answer} ✗ (correct: {english})")

percentage = correct / len(words) * 100
print(f"Score: {correct}/{len(words)} ({percentage:.0f}%)")

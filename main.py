questions = {
    "Сколько планет в солнечной системе": "8",
    "какого цвета небо": "синего"
}

score = 0

for q, a in questions.items():
    user_answer = input(q + " ")
    if user_answer.lower() == a.lower():
        print("Правильно")
        score += 1
    else:
        print("Неправильно")

        print(f"Ваш результат: {score} из {len(questions)}")
        print(1)
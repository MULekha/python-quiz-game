# Interactive Quiz Game
# Step 1: Get the user's name
name = input("What's your name? ")
print("Hello, " + name + "! Let's begin the quiz.")
print()

# Step 2: Set up the score counter
score = 0

# Step 3: Store the questions
questions = [
    {"question": "What is the time complexity of a binary search?", "options": "A) O(n)   B) O(log n)   C) O(n^2)", "answer": "B"},
    {"question": "Which planet has the shortest day in the solar system?", "options": "A) Earth   B) Jupiter   C) Mars", "answer": "B"},
    {"question": "In Python, what data type is immutable: list or tuple?", "options": "A) List   B) Tuple   C) Both", "answer": "B"},
    {"question": "Who wrote the theory of relativity?", "options": "A) Newton   B) Einstein   C) Bohr", "answer": "B"},
    {"question": "What does HTML stand for?", "options": "A) HyperText Markup Language   B) HighText Machine Language   C) HyperTransfer Markup Language", "answer": "A"},
    {"question": "What is the output of 7 // 2 in Python?", "options": "A) 3.5   B) 3   C) 4", "answer": "B"},
    {"question": "Which country has the most natural lakes?", "options": "A) Canada   B) Russia   C) USA", "answer": "A"},
]

# Step 4: Loop through each question
for q in questions:
    print(q["question"])
    print(q["options"])
    answer = input("Your answer: ")

    # Step 5: Check if the answer is correct
    if answer.upper() == q["answer"]:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong! The correct answer was " + q["answer"])
    print()

# Step 6: Show the final score
print("Quiz complete!")
print(name + ", you scored " + str(score) + " out of " + str(len(questions)))

# Step 7: Give feedback based on score
if score == len(questions):
    print("Perfect score! Well done!")
elif score >= len(questions) / 2:
    print("Good job!")
else:
    print("Better luck next time!")

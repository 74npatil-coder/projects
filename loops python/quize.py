# def run_quiz(questions):
#     score = 0

#     for question in questions:
#         print("\n" + question["question"])
#         for option in question["options"]:
#             print(option)

#         answer = input("👉 Enter your answer (A/B/C/D): ").upper()
#         if answer == question["answer"]:
#             print("✅ Correct!")
#             score += 1
#         else:
#             print(f"❌ Wrong! The correct answer is {question['answer']}.")

#     print(f"\n🏁 Quiz Finished! Your score: {score}/{len(questions)}")

# # Define quiz questions
# quiz_questions = [
#     {
#         "question": "1. What is the capital of France?",
#         "options": ["A. London", "B. Berlin", "C. Paris", "D. Madrid"],
#         "answer": "C"
#     },
#     {
#         "question": "2. Which planet is known as the Red Planet?",
#         "options": ["A. Earth", "B. Mars", "C. Jupiter", "D. Venus"],
#         "answer": "B"
#     },
#     {
#         "question": "3. What is 5 * 6?",
#         "options": ["A. 11", "B. 30", "C. 35", "D. 20"],
#         "answer": "B"
#     },
#     {
#         "question": "4. Who wrote 'Romeo and Juliet'?",
#         "options": ["A. Charles Dickens", "B. J.K. Rowling", "C. William Shakespeare", "D. Mark Twain"],
#         "answer": "C"
#     }
# ]

# # Run the quiz
# run_quiz(quiz_questions)




def run(questions):
    score=0
    for question in questions:
        print(question["question"])
        for option in question["options"]:
            print(option)
        ans=input("Enter your choice:").upper()
        if ans==question["answer"]:
            print("correct!!!!")
            score+=1
        else:
            print(f"wrong anser correct is {question["answer"]}")
    print(f"your score is {score}/{len(questions)}")


quize_question=[
    {
        "question": "1. What is the capital of France?",
        "options": ["A. London", "B. Berlin", "C. Paris", "D. Madrid"],
        "answer": "C"
    },
    {
        "question": "2. Which planet is known as the Red Planet?",
        "options": ["A. Earth", "B. Mars", "C. Jupiter", "D. Venus"],
        "answer": "B"
    },
    {

        "question": "3. What is 5 * 6?",
        "options": ["A. 11", "B. 30", "C. 35", "D. 20"],
        "answer": "B"

    },
    {
         "question": "4. Who wrote 'Romeo and Juliet'?",
         "options": ["A. Charles Dickens", "B. J.K. Rowling", "C. William Shakespeare", "D. Mark Twain"],
         "answer": "C"
    }


]
run(quize_question)
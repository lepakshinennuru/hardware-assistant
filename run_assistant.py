
from ai_assistant import answer_hardware_question

print("===== LINUX HARDWARE Q&A ASSISTANT =====")

while True:
    question = input("\nAsk a hardware question (type exit to quit): ")

    if question.lower() == "exit":
        print("Thank you for using the assistant!")
        break

    answer = answer_hardware_question(question)

    print("\nAssistant:", answer)

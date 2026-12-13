
from ai_assistant import answer_hardware_question, reset_conversation

print("===== GEMINI HARDWARE Q&A ASSISTANT =====")
print("Type 'exit' to quit.")
print("Type 'reset' to clear conversation history.")

while True:

    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        print("Assistant: Goodbye!")
        break

    if question.lower() == "reset":
        print("\nAssistant:", reset_conversation())
        continue

    if not question:
        print("Please enter a question.")
        continue

    print("\nThinking...\n")

    answer = answer_hardware_question(question)

    print("Assistant:", answer)

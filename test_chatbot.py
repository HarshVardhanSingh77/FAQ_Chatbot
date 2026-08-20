from chatbot.chatbot import FAQChatbot


# Create the chatbot
bot = FAQChatbot("data/faqs.json")


# Questions we want to test
questions = [
    "What are the admission requirements?",
    "Which qualifications do I need for admission?",
    "How much is tuition?",
    "Can I pay my fees in installments?",
    "Where can I find the exam timetable?",
    "Can I stay in the hostel?",
    "What are the library timings?",
    "What is the weather today?"
]


# Test every question
for question in questions:

    result = bot.get_response(question)

    print("\nQuestion:", question)
    print("Matched FAQ:", result["question"])
    print("Answer:", result["answer"])
    print("Similarity:", round(result["score"], 3))
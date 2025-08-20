from faq_chatbot import FAQChatbot

chatbot = FAQChatbot()

print("Welcome to AI FAQ Chatbot! (type 'exit' to quit)")

while True:
    query = input("You: ")
    if query.lower() == "exit":
        break
    print("Bot:", chatbot.get_answer(query))

import streamlit as st
from faq_chatbot import FAQChatbot

# Initialize chatbot
chatbot = FAQChatbot()

st.set_page_config(page_title="AI FAQ Chatbot", page_icon="🤖", layout="centered")

st.title("🤖 AI FAQ Chatbot")
st.markdown("Ask me anything about **AI, ML, Programming, Software, or General IT**!")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.text_input("💬 Your Question:")

if st.button("Ask"):
    if user_input.strip():
        answer = chatbot.get_answer(user_input)
        st.session_state.chat_history.append(("You", user_input))
        st.session_state.chat_history.append(("Bot", answer))

# Display chat history
for role, msg in st.session_state.chat_history:
    if role == "You":
        st.markdown(f"**🧑 You:** {msg}")
    else:
        st.markdown(f"**🤖 Bot:** {msg}")

if st.button("Clear Chat"):
    st.session_state.chat_history = []


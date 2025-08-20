import streamlit as st
import json
import difflib
import requests

# Load FAQs from JSON
def load_faqs():
    with open("faq.json", "r", encoding="utf-8") as file:
        return json.load(file)

faqs = load_faqs()

# Find best matching answer from FAQ
def find_answer(user_question):
    questions = [faq["question"] for faq in faqs]
    match = difflib.get_close_matches(user_question, questions, n=1, cutoff=0.6)
    if match:
        for faq in faqs:
            if faq["question"] == match[0]:
                return faq["answer"]
    return None  # not found in FAQ

# Google search fallback
def google_fallback(query):
    url = f"https://api.duckduckgo.com/?q={query}&format=json"
    response = requests.get(url).json()
    if response.get("AbstractText"):
        return response["AbstractText"]
    elif response.get("RelatedTopics"):
        for topic in response["RelatedTopics"]:
            if "Text" in topic:
                return topic["Text"]
    return "Sorry, I couldn’t find an answer on Google either."

# Streamlit UI
st.set_page_config(page_title="AI FAQ Chatbot", page_icon="🤖", layout="centered")

st.title("🤖 AI FAQ Chatbot")
st.markdown("Ask me anything about **AI, ML, Programming, Software, or General IT**!")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.text_input("💬 Your Question:")

if st.button("Ask"):
    if user_input.strip():
        faq_answer = find_answer(user_input)
        if faq_answer:
            answer = faq_answer
        else:
            answer = google_fallback(user_input)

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

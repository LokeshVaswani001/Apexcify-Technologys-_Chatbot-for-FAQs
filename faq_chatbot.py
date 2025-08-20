import json
import difflib
import requests
import streamlit as st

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

# Google search fallback (DuckDuckGo API)
def google_fallback(query):
    url = f"https://api.duckduckgo.com/?q={query}&format=json"
    response = requests.get(url).json()
    if response.get("AbstractText"):
        return response["AbstractText"]
    elif response.get("RelatedTopics"):
        for topic in response["RelatedTopics"]:
            if "Text" in topic:
                return topic["Text"]
    return "❌ Sorry, I couldn’t find an answer on Google either."

# ---------------- STREAMLIT UI ---------------- #
st.set_page_config(page_title="FAQ Chatbot", page_icon="🤖", layout="wide")

# Custom CSS for professional look
st.markdown("""
    <style>
    body {
        font-family: 'Segoe UI', sans-serif;
        background-color: #f5f7fa;
    }
    .main {
        padding: 20px;
        background: white;
        border-radius: 20px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.1);
    }
    .stChatInput {
        border-radius: 25px !important;
        border: 2px solid #FF4B4B !important;
        padding: 10px !important;
    }
    .user-msg {
        background: #FF4B4B;
        color: white;
        padding: 12px 18px;
        border-radius: 20px 20px 0 20px;
        margin: 8px 0;
        max-width: 70%;
        float: right;
        clear: both;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .bot-msg {
        background: #f1f1f1;
        color: #333;
        padding: 12px 18px;
        border-radius: 20px 20px 20px 0;
        margin: 8px 0;
        max-width: 70%;
        float: left;
        clear: both;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h2 style='text-align:center; color:#FF4B4B;'>🤖 FAQ Chatbot</h2>", unsafe_allow_html=True)

# Session state for chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.chat_input("Ask me anything...")

if user_input:
    faq_answer = find_answer(user_input)
    if faq_answer:
        bot_reply = faq_answer
    else:
        bot_reply = google_fallback(user_input)

    # Save conversation
    st.session_state.chat_history.append(("user", user_input))
    st.session_state.chat_history.append(("bot", bot_reply))

# Display chat history
for sender, msg in st.session_state.chat_history:
    if sender == "user":
        st.markdown(f"<div class='user-msg'>{msg}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot-msg'>{msg}</div>", unsafe_allow_html=True)

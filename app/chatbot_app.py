import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from src.chatbot import AdvancedChatbot


st.set_page_config(page_title="Customer Support Chatbot", layout="centered")

bot = AdvancedChatbot()

st.title("💬 Customer Support Chatbot")
st.write("Ask me anything related to billing, refund, technical issues, etc.")

# Chat interface
if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.text_input("You:", "")

if st.button("Send"):
    if user_input.strip() != "":
        # User message
        st.session_state.messages.append(("You", user_input))

        # Bot response
        bot_reply = bot.respond(user_input)
        st.session_state.messages.append(("Bot", bot_reply))

# Display chat history
for sender, message in st.session_state.messages:
    if sender == "You":
        st.write(f"👤 **You:** {message}")
    else:
        st.write(f"🤖 **Bot:** {message}")

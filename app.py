# app.py (Updated)
import streamlit as st
from chatbot import build_chain

st.set_page_config(page_title="🧠 RAG Chatbot", layout="wide")
st.title("🔍 RAG Chatbot with Web Scraping")

# Website input
web_url = st.text_input("🌐 Optional: Enter a website to scrape:", placeholder="https://example.com")

# Ask a question
query = st.text_input("💬 Ask your question:")

# Initialize chain
if "chain" not in st.session_state:
    if query or web_url:
        with st.spinner("🔄 Building chatbot..."):
            st.session_state.chain = build_chain(from_web_url=web_url)

# Display result
if query and st.session_state.get("chain"):
    with st.spinner("🤔 Thinking..."):
        response = st.session_state.chain.run(query)
        st.session_state.setdefault("chat_history", []).append(("You", query))
        st.session_state.chat_history.append(("Bot", response))

# Show chat history
for role, msg in st.session_state.get("chat_history", []):
    st.markdown(f"**{role}:** {msg}")

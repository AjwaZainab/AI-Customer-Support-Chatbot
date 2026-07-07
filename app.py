import streamlit as st

st.set_page_config(
    page_title="AI Customer Support Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Customer Support Chatbot")

st.write("Welcome! This is our AI Customer Support Chatbot.")

st.info("This project will use RAG + Gemini to answer questions from uploaded documents.")
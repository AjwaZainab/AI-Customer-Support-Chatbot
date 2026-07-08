import streamlit as st

# Page Configuration

st.set_page_config(
    page_title="AI Customer Support Chatbot",
    page_icon="🤖",
    layout="wide"
)
# ------------------------------
# Sidebar
# ------------------------------
with st.sidebar:

    st.header("📄 Documents")

    uploaded_file = st.file_uploader(
        "Upload a PDF",
        type=["pdf"]
    )

    st.divider()

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! 👋 I'm your AI Customer Support Assistant."
            }
        ]
        st.rerun()

    st.divider()

    st.markdown("### ℹ️ About")
    st.write(
        "This chatbot will answer questions using uploaded documents and AI."
    )

st.title("🤖 AI Customer Support Chatbot")

# Chat History

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! 👋 I'm your AI Customer Support Assistant. How can I help you today?"
        }
    ]


# Display Messages

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# User Input

user_prompt = st.chat_input("Type your message...")

if user_prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_prompt
        }
    )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": "This is a placeholder response. Soon I'll answer using AI!"
        }
    )

    st.rerun()
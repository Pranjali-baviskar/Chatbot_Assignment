# interface.py
import streamlit as st
from Flow_Chatbot import flow_app
from RAG_Chatbot import app

st.title("Chatbot Interface")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

mode = st.selectbox("Choose Chat Mode:", ["Flow Mode", "RAG Mode"])

# ------------------ FLOW MODE ------------------
if mode == "Flow Mode":
    st.write("### Guided Flow Chatbot")
    flow_app.run_flow_chatbot()

# ------------------ RAG MODE ------------------
elif mode == "RAG Mode":
    st.write("### Document Q&A Chatbot")
    question = st.text_input("Ask a question about the documents")
    if st.button("Ask"):
        if question:
            result = app.ask(question, st.session_state.chat_history)
            answer = result["answer"]
            st.session_state.chat_history.append((question, answer))

            for human_msg, ai_msg in st.session_state.chat_history:
                st.markdown(f"**You:** {human_msg}")
                st.markdown(f"**Chatbot:** {ai_msg}\n")

            if "context" in result:
                st.info(f"[Retrieved {len(result['context'])} relevant chunks]")
        else:
            st.warning("Please type a question!")

# Multi-Mode Chatbot (Flow + RAG)

## Overview
This project is a multi-mode chatbot that allows users to interact in two ways:
Flow Mode – A guided conversation where the chatbot asks questions step-by-step, validates responses, and provides a summary at the end. This mode is ideal for structured interactions such as surveys or onboarding.
RAG Mode – A document-based question-answering system. Users can ask free-form questions, and the chatbot retrieves relevant information from uploaded documents using a Retrieval-Augmented Generation (RAG) pipeline powered by embeddings and a vector database.
The chatbot can be accessed through a Streamlit web interface, offering an intuitive way to switch between modes and interact seamlessly.

## Features
- Step-wise question flow with validation.
- Document-based Q&A with retrieval from vector store.
- Simple Streamlit interface to switch between modes.

## Tools & Libraries
- Python 9+
- LangChain
- OpenAI API
- FAISS 
- Streamlit 
- dotenv (to store API keys securely)

## How to Run
1. Extract the ZIP file to a local folder.
2. Install dependencies: pip install -r requirements.txt
3. Add your OpenAI API key in a .env
    OPENAI_API_KEY=your_api_key_here
4. Run streamlit
    streamlit run main_chat.py
5. Select the preferred mode
    - Flow Chatbot
    - Rag Chatbot


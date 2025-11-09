

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain.chains import create_history_aware_retriever, create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()
OPENAI_API_KEY = os.getenv("OPEN_API_KEY")

base_dir = os.path.dirname(os.path.abspath(__file__))
pdf_path = os.path.join(base_dir, "files", "RAGPaper.pdf")

# LLM
llm = ChatOpenAI(model="gpt-4o", temperature=0, openai_api_key=OPENAI_API_KEY)

# Load PDF
pdf_reader = PyPDFLoader(pdf_path)
documents = pdf_reader.load()

# Split documents
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = text_splitter.split_documents(documents)

# Create embeddings
embeddings = OpenAIEmbeddings(api_key=OPENAI_API_KEY)
db = FAISS.from_documents(chunks, embeddings)

# Retriever
retriever = db.as_retriever(search_kwargs={"k": 4})

# Question Generator (History-Aware)
contextualize_prompt = ChatPromptTemplate.from_messages([
    ("system", "Reformulate follow-up questions into standalone questions."),
    MessagesPlaceholder("chat_history"),
    ("human", "{input}")
])
history_aware_retriever = create_history_aware_retriever(
    llm, retriever, contextualize_prompt
)

# QA Chain
qa_prompt = ChatPromptTemplate.from_messages([
    ("system", "Answer questions based on the following context. If unsure, say you don't know.\n\n{context}"),
    MessagesPlaceholder("chat_history"),
    ("human", "{input}")
])

question_answer_chain = create_stuff_documents_chain(llm, qa_prompt)

# Full RAG chain
rag_chain = create_retrieval_chain(history_aware_retriever, question_answer_chain)

def ask(question, chat_history):
    """
    Ask a question to the RAG chatbot.
    chat_history: list of (human, ai) tuples
    Returns answer and optionally retrieved context
    {context}
    """
    messages = []
    for human_msg, ai_msg in chat_history:
        messages.append(HumanMessage(content=human_msg))
        messages.append(AIMessage(content=ai_msg))
    result = rag_chain.invoke({"input": question, "chat_history": messages})
    return result

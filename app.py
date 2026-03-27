import streamlit as st
import os
from dotenv import load_dotenv

from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_classic.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate

load_dotenv()

st.title("🌐 Website Q&A Assistant")

url = st.text_input("Enter a website URL:")

if url:
    # Load website content
    loader = WebBaseLoader(url)
    docs = loader.load()

    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    chunks = splitter.split_documents(docs)

    # Embeddings + Vector Store (Faiss)
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY"),
    )
    db = FAISS.from_documents(chunks, embeddings)

    # LLM
    llm = ChatOpenAI(
        model="openai/gpt-4o-mini",
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY"),
    )

    # Prompt
    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template="""
        Answer the question using the context below.
        Keep the answer clean and concise.
        If you don't know, say "I don't know".

        Context:
        {context}

        Question:
        {question}
        """
    )

    retriever = db.as_retriever(search_kwargs={"k": 3})
    qa = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": prompt}
    )

    # Chat memory
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    query = st.chat_input("Ask a question about the website")
    if query:
        answer = qa.run(query)
        st.session_state.chat_history.append((query, answer))

    # Display chat
    for q, a in st.session_state.chat_history:
        with st.chat_message("user"):
            st.markdown(q)
        with st.chat_message("assistant"):
            st.markdown(a)
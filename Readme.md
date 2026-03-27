# 🌐 Website Q&A Assistant

An AI-powered Streamlit application that allows users to chat with any website. The app scrapes website content, indexes it into a vector store, and uses a RAG pipeline to answer user queries accurately based on the site's data.

## 🚀 Features

- **Web Scraping**: Automatically extracts text content from a provided URL.
- **Vector Search**: Uses FAISS for fast similarity searching of document chunks.
- **RAG Pipeline**: Powered by LangChain and OpenRouter (GPT-4o-mini).
- **Chat Interface**: A clean, persistent chat history built with Streamlit's native chat components.

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Orchestration**: LangChain
- **Embeddings**: OpenAI text-embedding-3-small 
- **LLM**: OpenAI gpt-4o-mini 
- **Vector Database**: FAISS

## ⚙️ Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/website-qa-assistant.git
   cd website-qa-assistant
   ```

2. **Install dependencies**:
   ```bash
   pip install streamlit langchain langchain-openai langchain-community langchain-text-splitters faiss-cpu python-dotenv beautifulsoup4
   ```

3. **Environment Variables**:
   Create a `.env` file in the root directory and add your OpenRouter key:
   ```env
   API_KEY=your_api_key_here
   ```

## 🏃 Running the App

Start the Streamlit server by running:

```bash
streamlit run app.py
```

1. Paste a URL into the input field.
2. Wait for the content to be indexed.
3. Ask questions in the chat box at the bottom!

## 🧠 How it Works

1. **Loading**: WebBaseLoader fetches the HTML content and extracts text.
2. **Splitting**: RecursiveCharacterTextSplitter breaks text into 800-character chunks to fit LLM context windows.
3. **Embedding**: Text is converted into vectors using OpenAI's embedding model.
4. **Retrieval**: When you ask a question, the app finds the top 3 most relevant chunks from the FAISS database.
5. **Generation**: The LLM synthesizes an answer using only the retrieved context.

## ⚠️ Important Note

This tool is for **educational purposes**. Ensure you have permission to scrape websites or check their `robots.txt` before use.
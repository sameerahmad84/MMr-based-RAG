# chatbot.py (Updated)
import os
from dotenv import load_dotenv
from scraper import scrape_website
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
from langchain.chat_models import ChatOpenAI
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain.document_loaders import TextLoader

load_dotenv()

def build_chain(from_web_url=None):
    docs = []

    # Load text file
    if os.path.exists("knowledge_base.txt"):
        from langchain.document_loaders import TextLoader
        docs += TextLoader("knowledge_base.txt").load()

    # Optionally scrape web content
    if from_web_url:
        web_docs = scrape_website(from_web_url)
        docs += web_docs

    # Split text
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    chunks = splitter.split_documents(docs)

    # Create embeddings
    embedding = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(chunks, embedding)
    retriever = vectorstore.as_retriever(search_type="mmr", search_kwargs={"k": 5})

    # Setup LLM and memory
    llm = ChatOpenAI(temperature=0.2, model="gpt-3.5-turbo")
    memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

    # Build RAG pipeline
    chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=retriever,
        memory=memory,
        verbose=True
    )
    return chain

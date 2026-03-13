import os
from PyPDF2 import PdfReader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from models.embeddings import get_embeddings_model

def process_documents(uploaded_files):
    """Process uploaded PDF files and return a FAISS vector store"""
    text = ""
    for file in uploaded_files:
        pdf_reader = PdfReader(file)
        for page in pdf_reader.pages:
            text += page.extract_text()
            
    if not text.strip():
        raise ValueError("No text could be extracted from the uploaded PDF documents.")

    # Split text into chunks
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_text(text)
    
    if not chunks:
        raise ValueError("Documents were processed but no usable text chunks were created.")

    # Create vector store
    embeddings = get_embeddings_model()
    vector_store = FAISS.from_texts(texts=chunks, embedding=embeddings)
    return vector_store

def get_rag_chain_response(vector_store, query, chat_model):
    """Retrieve relevant chunks and get a response from the LLM"""
    docs = vector_store.similarity_search(query, k=3)
    context = "\n\n".join([doc.page_content for doc in docs])
    
    prompt = f"""
    You are an intelligent assistant. Use the following pieces of context to answer the user's question. 
    If you don't know the answer based on the context, just say that you don't know, don't try to make up an answer.
    
    Context:
    {context}
    
    Question: {query}
    
    Answer:
    """
    
    response = chat_model.invoke(prompt)
    return response.content

import streamlit as st
import os
import sys
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# Add the project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from models.llm import get_chatgroq_model
from utils.rag_utils import process_documents, get_rag_chain_response
from utils.search_utils import get_search_augmented_response

def get_chat_response(chat_model, messages, system_prompt, mode="Concise"):
    """Get response from the chat model"""
    try:
        # Prepare messages for the model
        formatted_messages = [SystemMessage(content=system_prompt)]
        
        # Add conversation history
        for msg in messages:
            if msg["role"] == "user":
                formatted_messages.append(HumanMessage(content=msg["content"]))
            else:
                formatted_messages.append(AIMessage(content=msg["content"]))
        
        # Handle response modes
        if mode == "Concise":
            formatted_messages.append(SystemMessage(content="Please provide a short, summarized reply."))
        else:
            formatted_messages.append(SystemMessage(content="Please provide an expanded, in-depth response."))
            
        # Get response from model
        response = chat_model.invoke(formatted_messages)
        return response.content
    
    except Exception as e:
        return f"Error getting response: {str(e)}"

def instructions_page():
    """Instructions and setup page"""
    st.title("The Chatbot Blueprint")
    st.markdown("Welcome! Follow these instructions to set up and use the chatbot.")
    
    st.markdown("""
    ## 🔧 Installation
                 
    First, install the required dependencies:
    
    ```bash
    pip install -r requirements.txt
    ```
    
    ## 🔑 API Key Setup
    
    You'll need API keys from your chosen provider. Rename `.env.template` to `.env` and fill in:
    - `GROQ_API_KEY`: Get from [Groq Console](https://console.groq.com/keys)
    - `TAVILY_API_KEY`: Get from [Tavily AI](https://tavily.com/) (Required for Web Search)
    
    ## 🚀 Features
    - **RAG Integration**: Upload PDFs to chat with your documents.
    - **Web Search**: Enable real-time search for when the LLM lacks knowledge.
    - **Response Modes**: Toggle between Concise and Detailed responses.
    """)

def chat_page():
    """Main chat interface page"""
    st.title("🤖 AI ChatBot")
    
    # Sidebar configurations
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Response Mode
        response_mode = st.radio("Response mode:", ["Concise", "Detailed"])
        
        # Tool Selection
        st.header("🛠️ Tools")
        enable_rag = st.checkbox("Enable RAG (Doc Chat)")
        enable_search = st.checkbox("Enable Web Search")
        
        # File Upload for RAG
        vector_store = None
        if enable_rag:
            uploaded_files = st.file_uploader("Upload PDF documents:", type="pdf", accept_multiple_files=True)
            if uploaded_files:
                try:
                    vector_store = process_documents(uploaded_files)
                    st.success("Documents processed successfully!")
                except ValueError as e:
                    st.error(f"❌ {str(e)}")
                    vector_store = None
                except Exception as e:
                    st.error(f"❌ An unexpected error occurred: {str(e)}")
                    vector_store = None
                    
        st.divider()
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Main chat loop
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        with st.chat_message("user"):
            st.markdown(prompt)
        
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    chat_model = get_chatgroq_model()
                except Exception as e:
                    st.error(f"⚠️ {str(e)}")
                    st.info("Check the **Instructions** page for help with setting up your API keys.")
                    st.stop()
                
                # Logic to determine which tool to use
                if enable_rag and vector_store:
                    response = get_rag_chain_response(vector_store, prompt, chat_model)
                elif enable_search:
                    response = get_search_augmented_response(prompt, chat_model)
                else:
                    response = get_chat_response(chat_model, st.session_state.messages, "", response_mode)
                
                st.markdown(response)
        
        st.session_state.messages.append({"role": "assistant", "content": response})

def main():
    st.set_page_config(
        page_title="NeoStats AI Chatbot",
        page_icon="🤖",
        layout="wide"
    )
    
    # Navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Go to:", ["Chat", "Instructions"])
    
    if page == "Instructions":
        instructions_page()
    else:
        chat_page()

if __name__ == "__main__":
    main()
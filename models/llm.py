import os
from langchain_groq import ChatGroq
from config.config import Config

def get_chatgroq_model(model_name=None, temperature=0.7):
    """Initialize and return the Groq chat model"""
    try:
        model = model_name or Config.DEFAULT_GROQ_MODEL
        groq_model = ChatGroq(
            api_key=Config.GROQ_API_KEY,
            model=model,
            temperature=temperature
        )
        return groq_model
    except Exception as e:
        raise RuntimeError(f"Failed to initialize Groq model: {str(e)}")
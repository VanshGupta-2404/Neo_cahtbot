from langchain_huggingface import HuggingFaceEmbeddings
from config.config import Config

def get_embeddings_model():
    """Initialize and return the HuggingFace embeddings model"""
    try:
        embeddings = HuggingFaceEmbeddings(model_name=Config.EMBEDDING_MODEL)
        return embeddings
    except Exception as e:
        raise RuntimeError(f"Failed to initialize embeddings model: {str(e)}")

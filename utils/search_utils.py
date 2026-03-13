from langchain_community.tools.tavily_search import TavilySearchResults
from config.config import Config

def perform_web_search(query):
    """Perform a web search using Tavily"""
    try:
        search = TavilySearchResults(tavily_api_key=Config.TAVILY_API_KEY)
        results = search.run(query)
        return results
    except Exception as e:
        return f"Error performing web search: {str(e)}"

def get_search_augmented_response(query, chat_model):
    """Perform web search and get an augmented response from the LLM"""
    search_results = perform_web_search(query)
    
    prompt = f"""
    You are an intelligent assistant with access to real-time web search results.
    Answer the user's question based on the provided search results.
    
    Search Results:
    {search_results}
    
    Question: {query}
    
    Answer:
    """
    
    response = chat_model.invoke(prompt)
    return response.content

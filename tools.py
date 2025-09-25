"""Research assistant tools for web search, Wikipedia queries, and file operations."""

from datetime import datetime
from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.tools import Tool

def save_to_text(data: str, filename: str = "research_output.txt") -> str:
    """Save research data to a text file with timestamp.
    
    Args:
        data: The text data to save
        filename: The output filename (default: research_output.txt)
        
    Returns:
        Success message string
    """
    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        formatted_text = f"--- Research Output ---\nTimestamp: {timestamp}\n\n{data}\n\n"
        
        with open(filename, "a", encoding="utf-8") as f:
            f.write(formatted_text)
            
        return f"Data successfully saved to {filename}"
    except Exception as e:
        return f"Error saving to {filename}: {str(e)}"

# File save tool
save_tool = Tool(
    name="save_text_to_file",
    func=save_to_text,
    description="Save research results and findings to a text file for later reference. Use this when the user asks to save, store, or keep the research output.",
)

# Web search tool with fallback
try:
    search = DuckDuckGoSearchRun()
    search_tool = Tool(
        name="search",
        func=search.run,
        description="Search the web for current information and recent developments.",
    )
except Exception as e:
    print(f"Warning: DuckDuckGo search unavailable: {e}")
    
    def dummy_search(query: str) -> str:
        return f"Web search currently unavailable. Please try Wikipedia search for: {query}"
    
    search_tool = Tool(
        name="search",
        func=dummy_search,
        description="Web search (currently unavailable due to SSL issues)",
    )

# Wikipedia search tool
api_wrapper = WikipediaAPIWrapper(
    top_k_results=1, 
    doc_content_chars_max=2000  # Increased for more comprehensive results
)
wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper)

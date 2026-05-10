from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch


'''
tavily= TavilyClient()

@tool
def search(query:str) -> str:
    """This is a tool that searches the web for the given query and return a summary of the results.
    Args:        query (str): The search query.
    Returns:        str: A summary of the search results.
    
    Example:        search("What is the weather in Tokyo?") -> "Tokyo weather is sunny"
    """
    # In a real implementation, this would call an external search API.
    # Here, we'll just return a mock response.
    print(f"Searching for {query}")
    return tavily.search(query=query)
'''
llm = ChatOpenAI()
#tools = [search]

tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages": [HumanMessage(content="search for 3 job postings for a Digital User Experience role using Tools, Tachyon, Nextthink, Systrack on LinkedIn for Canada")]})     
    print(result)
    
if __name__ == "__main__":
    main()

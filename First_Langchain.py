from dotenv import load_dotenv
from langchain_core.prompts import  PromptTemplate
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

load_dotenv()

  
def main():
    print("Hello from langchain-course!")
    
    information = """
    Sir Isaac Newton was an English polymath who was a mathematician, physicist, astronomer, alchemist, theologian, author and inventor.
    He was a key figure in the Scientific Revolution and the Enlightenment that followed
    """

    summary_template = """
    given the information {information} about the person I want you to create:
    1. A short summary
    2. Two interesting facts about them
    """
    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    llm = ChatOpenAI(temperature=0,model="gpt-5")
    
    #llm = ChatOllama(temperature=0,model="gemma3:270m")

    chain = summary_prompt_template | llm
    response= chain.invoke(input={"information": information})
    print(response.content)
    
if __name__ == "__main__":
    main()

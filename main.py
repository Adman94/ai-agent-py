from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_tool_calling_agent, AgentExecutor
from tools import search_tool, wiki_tool, save_tool

load_dotenv()

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str] = []

def extract_tools_used(intermediate_steps):
    """Extract tool names from intermediate steps"""
    tools_used = []
    for action, observation in intermediate_steps:
        tool_name = action.tool
        if tool_name not in tools_used:
            tools_used.append(tool_name)
    return tools_used

def main():
    # Configure LLM (can switch between OpenAI and Anthropic)
    llm = ChatOpenAI(model="gpt-4o")
    # llm = ChatAnthropic(model="claude-3-5-sonnet-20241022")
    parser = PydanticOutputParser(pydantic_object=ResearchResponse)
    
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are a research assistant that will help generate a research paper. Answer the user query and use necessary tools.
            
            If the user asks to save, store, or keep the results:
            1. First conduct your research using wikipedia and search tools
            2. Then use the save_text_to_file tool to save your complete findings
            3. Finally, provide your structured response
            
            If the user does not ask to save, just provide the structured response.
            DO NOT include a tools_used field - that will be added automatically.
            {format_instructions}
            """,
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]).partial(format_instructions=parser.get_format_instructions())
    
    tools = [search_tool, wiki_tool, save_tool]
    agent = create_tool_calling_agent(llm=llm, prompt=prompt, tools=tools)
    agent_executor = AgentExecutor(
        agent=agent, 
        tools=tools, 
        verbose=True, 
        return_intermediate_steps=True
    )
    
    query = input("What is it that you'd like to research about?\n\n")
    
    # Determine if the user requested saving (cover more verbs)
    lower_q = query.lower()
    save_keywords = ["save", "store", "keep", "write", "persist", "record", "export"]
    should_save = any(kw in lower_q for kw in save_keywords) or ("to file" in lower_q or "into a file" in lower_q)
    
    try:
        raw_response = agent_executor.invoke({"query": query})
        
        # Parse the structured response
        structured_response = parser.parse(raw_response.get("output"))
        tools_used = extract_tools_used(raw_response.get("intermediate_steps", []))
        structured_response.tools_used = tools_used
        
        print(f"\nstructured_response:\n{structured_response}\n")
        
        # Always save locally via save_tool when the user requested saving
        if should_save:
            print("Saving research results as requested...")
            formatted_output = f"""Research Results for: {structured_response.topic}

Summary: {structured_response.summary}

Sources:
{chr(10).join(f"- {source}" for source in structured_response.sources)}

Tools Used: {', '.join(structured_response.tools_used)}
"""
            save_result = save_tool.func(formatted_output)
            print(f"Save result: {save_result}")
            if "save_text_to_file" not in structured_response.tools_used:
                structured_response.tools_used.append("save_text_to_file")
            
    except Exception as e:
        print(f"Error parsing response: {e}")
        print(f"Raw Response: {raw_response}")

if __name__ == "__main__":
    main()

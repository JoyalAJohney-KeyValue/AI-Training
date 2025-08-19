from google.adk.agents.llm_agent import Agent

qa_agent = Agent(
    model='gemini-2.5-flash',
    name='qa_agent',
    description='Question Answering Agent',
    instruction="""
        You are a helpful assistant that can answer questions.
        
        Here is some information about the user:
        Name:
        {user_name}

        Preferences:
        {user_preferences}
    """,
)

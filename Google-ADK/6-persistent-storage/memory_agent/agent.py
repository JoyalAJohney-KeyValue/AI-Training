from google.adk.agents.llm_agent import Agent

memory_agent = Agent(
    model='gemini-2.5-flash',
    name='memory_agent',
    description='A helpful assistant that can remember user reminders.',
    instruction='You are a helpful assistant that can remember user reminders.',
)

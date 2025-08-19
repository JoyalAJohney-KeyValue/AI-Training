import os
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm


model = LiteLlm(
    model='anthropic/claude-sonnet-4-20250514',
    api_key=os.getenv('ANTHROPIC_API_KEY'),
)

root_agent = Agent(
    model=model,
    name='joke_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)

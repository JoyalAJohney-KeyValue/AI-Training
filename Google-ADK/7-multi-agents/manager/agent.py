from google.adk.agents.llm_agent import Agent
from google.adk.tools.agent_tool import AgentTool
from .sub_agents.stock_analyst.agent import stock_analyst
from .sub_agents.funny_nerd.agent import funny_nerd
from .sub_agents.news_analyst.agent import news_analyst

root_agent = Agent(
    model='gemini-2.5-flash',
    name='manager',
    description='Manager agent that delegates tasks to the appropriate agents',
    instruction="""
    You are a manager agent that is responsible for overseeing the work of the other agents.

    Always delegate the task to the appropriate agent. Use your best judgement 
    to determine which agent to delegate to.

    You are responsible for delegating tasks to the following agent:
    - stock_analyst
    - funny_nerd

    You also have access to the following tools:
    - news_analyst
    - get_current_time
    """,
    sub_agents=[stock_analyst, funny_nerd],
    tools=[AgentTool(news_analyst)], # Since subagents cannot access built-in tools, we need to pass them as AgentTools to root agent
)

from google.adk.agents.llm_agent import Agent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset, StdioServerParameters
import os
import json
from .prompt import NOTION_PROMPT

# MCP 
NOTION_API_KEY = os.getenv('NOTION_API_KEY')
NOTION_MCP_HEADER = json.dumps({
    "Authorization": f"Bearer {NOTION_API_KEY}",
    "Notion-Version": "2022-06-28"
})  


root_agent = Agent(
    model='gemini-2.5-flash',
    name='tool_agent',
    description='Tool agent.',
    instruction=NOTION_PROMPT,
    tools=[
        MCPToolset(
            connection_params=StdioServerParameters(
                command="npx",
                args=["-y", "@notionhq/notion-mcp-server"],
                env={"OPENAPI_MCP_HEADERS": NOTION_MCP_HEADER},
            )
        )
    ]
)


    
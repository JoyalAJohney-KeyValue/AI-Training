import os
import asyncio
from dotenv import load_dotenv
from datetime import datetime
import uuid

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

# Import the agent
from qa_agent.agent import qa_agent

# Load environment variables
load_dotenv()

# Setup session service
session_service = InMemorySessionService()

# Define initial state
initial_state = {
    "user_name": "User",
    "chat_history": [],
    "user_preferences": {
        "favorite_color": "Unknown",
        "favorite_food": "Unknown",
    },
    "first_interaction": datetime.now().isoformat()
}

# Create or retrieve session
async def get_or_create_session(app_name, user_id):
    sessions = await session_service.list_sessions(app_name=app_name, user_id=user_id)

    if sessions and len(sessions.sessions) > 0:
        return sessions.sessions[0].id
    else:
        session_id = str(uuid.uuid4())
        await session_service.create_session(
            app_name=app_name,
            user_id=user_id,
            session_id=session_id,
            state=initial_state
        )
        return session_id

# Process agent response
def process_agent_response(event):
    """Process the agent response and return the final response"""
    # Check if this is the final response event
    if event.is_final_response():
        if event.content and event.content.parts and len(event.content.parts) > 0:
            if hasattr(event.content.parts[0], 'text') and event.content.parts[0].text:
                return event.content.parts[0].text.strip()
    return None

# Update preferences in state
def update_preferences(session, key, value):
    if key in session.state["user_preferences"]:
        session.state["user_preferences"][key] = value
        return True
    return False

# Main chat loop
async def main():
    app_name = "PreferenceChat"
    user_id = "interactive_user"
    session_id = await get_or_create_session(app_name, user_id)

    # Create runner
    runner = Runner(
        agent=qa_agent,
        app_name=app_name,
        session_service=session_service
    )

    print("Welcome to PreferenceChat! Type 'exit' to quit.")
    print("You can set preferences with: 'set preference [key] [value]'")
    print("Example: set preference favorite_color blue\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            break

        # Check for preference setting command
        if user_input.lower().startswith("set preference "):
            parts = user_input.split(" ", 3)
            if len(parts) == 4:
                _, _, key, value = parts
                session = await session_service.get_session(
                    app_name=app_name,
                    user_id=user_id,
                    session_id=session_id
                )
                if update_preferences(session, key, value):
                    print(f"Agent: I've updated your {key} to {value}.")
                    continue

        # Create message and run agent
        message = types.Content(
            role="user",
            parts=[types.Part(text=user_input)]
        )

        agent_response = None
        async for event in runner.run_async(
            user_id=user_id,
            session_id=session_id,
            new_message=message
        ):
            response = process_agent_response(event)
            if response:
                agent_response = response
        print(f"Agent: {agent_response}")

        # Update chat history in state
        session = await session_service.get_session(
            app_name=app_name,
            user_id=user_id,
            session_id=session_id
        )

        # Add to chat history
        session.state["chat_history"].append({
            "timestamp": datetime.now().isoformat(),
            "user": user_input,
            "agent": agent_response
        })

        # Also update last interaction time
        session.state["last_interaction"] = datetime.now().isoformat()

if __name__ == "__main__":
    asyncio.run(main())
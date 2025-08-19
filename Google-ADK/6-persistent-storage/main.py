import asyncio
from dotenv import load_dotenv
from utils import call_agent_async
from google.adk.runners import Runner
from memory_agent.agent import memory_agent
from google.adk.sessions import DatabaseSessionService

load_dotenv()

db_url = "sqlite:///./my_database.db"
session_service = DatabaseSessionService(db_url)

initial_state = {
    "user_name": "John Doe",
    "reminders": []
}

async def main():
    APP_NAME = "Reminder App"
    USER_ID = "user123"

    # Check for existing session for this user
    existing_session = await session_service.list_sessions(
        app_name=APP_NAME, user_id=USER_ID
    )

    # ===== Session Management =====
    if existing_session and len(existing_session.sessions) > 0:
        SESSION_ID = existing_session.sessions[0].id
        print(f"Continuing existing session: {SESSION_ID}")
    else:
        new_session = await session_service.create_session(
            app_name=APP_NAME,
            user_id=USER_ID,
            state=initial_state,
        )
        SESSION_ID = new_session.id
        print(f"Created new session: {SESSION_ID}")


    # ===== Run the agent =====
    runner = Runner(
        agent=memory_agent,
        app_name=APP_NAME,
        session_service=session_service,
    )

    print("Welcome to the Reminder App! Type 'quit' to exit.")

    # ===== Conversation Loop =====
    while True:
        user_input = input("You: ")

        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Ending conversation. Your session has been saved.")
            break

        # Process the user query through the agent
        await call_agent_async(runner, USER_ID, SESSION_ID, user_input) 


if __name__ == "__main__":
    asyncio.run(main())
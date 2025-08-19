import asyncio
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.agents.llm_agent import Agent
from google.adk.sessions import InMemorySessionService
from utils import call_agent_async, add_user_query_to_history
from customer_service_agent.agent import customer_service_agent


load_dotenv()

session_service = InMemorySessionService()

initial_state = {
    "user_name": "John Doe",
    "purchased_courses": [],
    "interaction_history": []
}


async def main_async():
    APP_NAME = "Customer Support"
    USER_ID = "user123"

    # Create a new session
    new_session = await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        state=initial_state,
    )
    SESSION_ID = new_session.id
    print(f"Created new session: {SESSION_ID}")

    # Agent Runner
    runner = Runner(
        agent=customer_service_agent,
        app_name=APP_NAME,
        session_service=session_service,
    )  


    # Converastion loop
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Ending conversation. Bye!")
            break
        
        add_user_query_to_history(session_service, APP_NAME, USER_ID, SESSION_ID, user_input)

        await call_agent_async(runner, USER_ID, SESSION_ID, user_input)


    # Final session state
    final_session = await session_service.get_session(
        app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID
    )

    print("\nFinal session state:")
    for key, value in final_session.state.items():
        print(f"{key}: {value}")



def main():
    """Entry point for the application"""
    asyncio.run(main_async())


if __name__ == "__main__":
    main()
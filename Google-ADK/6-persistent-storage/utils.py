from google.genai import types


async def call_agent_async(runner, user_id, session_id, query):
    """Call the agent asynchronously with the user's query"""
    content = types.Content(role="user", parts=[types.Part(text=query)])

    final_response = None

    try:
        async for event in runner.run_async(
            session_id=session_id, user_id=user_id, new_message=content
        ):
            # process each event and get final response if available
            response = await process_agent_response(event)
            if response:
                final_response = response
    except Exception as e:
        print(f"Error processing agent response: {e}")
        final_response = None

    print(f"Final response: {final_response}")
    return final_response


async def process_agent_response(event):
    """Process the agent response and return the final response"""
    print(f"Event ID: {event.id}, Author: {event.author}")


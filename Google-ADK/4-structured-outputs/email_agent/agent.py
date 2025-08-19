from google.adk.agents.llm_agent import Agent
from pydantic import BaseModel, Field

class EmailContent(BaseModel):
    """
    {
            "subject": "Subject line of the email",
            "body": "Email body here with proper paragraphs and formatting"
        }
    """
    subject: str = Field(description="The subject line of the email")
    body: str = Field(description="The body of the email")

root_agent = Agent(
    model='gemini-2.5-flash',
    name='email_agent',
    description='Generate professional emails with structured subject and body',
    instruction="""
        You are an Email generation assistant.
        Your task is to generate a professional email based on user's request.

        GUIDELINES:
        - Create appropriate subject line (concise and relevant)
        - Write a well structured body with:
            * Professional greeting
            * Clear and concise main content
            * Appropriate closing
            * Name and signature

        # IMPORTANT: Your response must be valid JSON matching this structure:
        
        DO NOT include any other text or explanations outside the JSON structure.
    """,
    output_schema=EmailContent,
    output_key='email'
)

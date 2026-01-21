import logging
import asyncio
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.genai.types import Content, Part

from agent import root_agent

from dotenv import load_dotenv

load_dotenv()

class _NoFunctionCallWarning(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        return "there are non-text parts in the response" not in record.getMessage()

logging.getLogger("google_genai.types").addFilter(_NoFunctionCallWarning())

APP_NAME="agents"
USER_ID="user1234"
SESSION_ID="1234"

# Session and Runner
async def setup_session_and_runner():
    session_service = InMemorySessionService()
    session = await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID)
    runner = Runner(agent=root_agent, app_name=APP_NAME, session_service=session_service)
    return session, runner

# Agent Interaction
async def call_agent_async(query):
    content = Content(role="user", parts=[Part(text=query)])
    session, runner = await setup_session_and_runner()
    events = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=content)

    async for event in events:
        if event.is_final_response():
            final_response = event.content.parts[0].text if event.content.parts else None
            return final_response

queries = [
    "What's the weather like in Paris tonight? Will it be suitable for our fireworks display?",
    "One of our guests is from Qwen. What can you tell me about their most popular model?",
    "Tell me about 'Lady Ada Lovelace'. What's her background and how is she related to me?",
    "What projects is she currently working on?",
    "I need to speak with 'Dr. Nikola Tesla' about recent advancements in wireless energy. Can you help me prepare for this conversation?",
]

if __name__ == "__main__":
    for query in queries:
        response = asyncio.run(call_agent_async(query))
        print("User's Query:")
        print(query)
        print("🎩 Alfred's Response:")
        print(response)
        print()
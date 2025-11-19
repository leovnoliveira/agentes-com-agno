from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.os import AgentOS
import os

from agno.db.sqlite import SqliteDb

from dotenv import load_dotenv
load_dotenv()

db = SqliteDb(db_file="tmp/first_os.db")

assistent = Agent(
    session_id="assistant-session",
    name="Assistant",
    model=OpenAIChat(id="gpt-5-mini", api_key=os.getenv("OPEN_AI_API_KEY"),
    reasoning_effort="low"),
    db = db,
    instructions=["You are a helpful AI assistant."],
    add_history_to_context=True,
    num_history_runs=5
)

agent_os = AgentOS(
    id="my-first-os",
    description="My first AgentOS",
    agents=[assistent],
)



assistent.print_response("Hello, can you help me with my project?", session_id="assistant-session")

app = agent_os.get_app()

if __name__ == "__main__":
    # Default port is 7777; change with port=...
    agent_os.serve(app="main:app", reload=True)


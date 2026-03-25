"""Configuração do AgentOS com um assistente baseado em OpenAI."""

from __future__ import annotations

import os

from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.openai import OpenAIChat
from agno.os import AgentOS
from dotenv import load_dotenv

SESSION_ID = "assistant-session"
AGENT_OS_ID = "my-first-os"
DATABASE_PATH = "tmp/first_os.db"
DEFAULT_MODEL_ID = "gpt-5-mini"


def get_openai_api_key() -> str:
    """Lê e valida a chave da OpenAI no ambiente."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("A variável de ambiente OPENAI_API_KEY não foi definida.")
    return api_key


def build_assistant(db: SqliteDb) -> Agent:
    """Cria o agente assistente com histórico persistente."""
    return Agent(
        session_id=SESSION_ID,
        name="Assistant",
        model=OpenAIChat(
            id=DEFAULT_MODEL_ID,
            api_key=get_openai_api_key(),
            reasoning_effort="low",
        ),
        db=db,
        instructions=["You are a helpful AI assistant."],
        add_history_to_context=True,
        num_history_runs=5,
    )


def build_agent_os() -> tuple[AgentOS, Agent]:
    """Monta o AgentOS e devolve a instância junto do assistente principal."""
    load_dotenv()

    db = SqliteDb(db_file=DATABASE_PATH)
    assistant = build_assistant(db)
    agent_os = AgentOS(
        id=AGENT_OS_ID,
        description="My first AgentOS",
        agents=[assistant],
    )
    return agent_os, assistant


agent_os, assistant = build_agent_os()
app = agent_os.get_app()


if __name__ == "__main__":
    assistant.print_response(
        "Hello, can you help me with my project?",
        session_id=SESSION_ID,
    )
    # Default port is 7777; change with port=...
    agent_os.serve(app="main:app", reload=True)

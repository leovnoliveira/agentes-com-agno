"""Agente pesquisador usando Groq + Tavily."""

from __future__ import annotations

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.tavily import TavilyTools
from dotenv import load_dotenv

DEFAULT_PROMPT = "Use suas ferramentas para pesquisar a temperatura atual em Naviraí-MS"


def build_research_agent() -> Agent:
    """Inicializa o agente com modelo e ferramentas necessárias."""
    load_dotenv()
    return Agent(
        model=Groq(id="llama-3.3-70b-versatile"),
        tools=[TavilyTools()],
    )


def main() -> None:
    agent = build_research_agent()
    agent.print_response(DEFAULT_PROMPT)


if __name__ == "__main__":
    main()

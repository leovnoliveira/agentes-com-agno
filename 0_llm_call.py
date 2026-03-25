"""Exemplo mínimo para configurar e obter um modelo OpenAI via Agno."""

from __future__ import annotations

import os

from agno.models.openai import OpenAIModel
from dotenv import load_dotenv

DEFAULT_MODEL_NAME = "gpt-3.5-turbo"


def build_model(model_name: str = DEFAULT_MODEL_NAME) -> OpenAIModel:
    """Cria uma instância de modelo OpenAI usando variáveis de ambiente."""
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("A variável de ambiente OPENAI_API_KEY não foi definida.")

    return OpenAIModel(model_name=model_name, api_key=api_key)


def main() -> None:
    model = build_model()
    print(f"Modelo configurado com sucesso: {model.model_name}")


if __name__ == "__main__":
    main()

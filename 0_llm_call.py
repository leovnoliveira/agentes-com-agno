from agno.models.openai import OpenAIModel
from agno.modlels.message import Message

from dotenv import load_dotenv
import os

load_dotenv()  # Carrega as variáveis de ambiente do arquivo .env

model = OpenAIModel(
    model_name="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")  # Obtém a chave da API do OpenAI das variáveis de ambiente
)
# agentes-com-agno

Este repositório reúne exemplos de agentes com **Agno**.

## Melhorias de Clean Code aplicadas

- **Responsabilidade única**: scripts foram quebrados em funções pequenas (`build_*`, `main`).
- **Nomes claros**: variáveis como `assistent` e `OPEN_AI_API_KEY` foram corrigidas.
- **Validação explícita**: chaves de API agora são validadas com mensagens objetivas.
- **Menos efeitos colaterais**: execução principal fica em `if __name__ == "__main__":`.
- **Constantes centralizadas**: IDs e caminhos relevantes ficam no topo dos arquivos.

## Pré-requisitos

- Python 3.11+
- Variáveis de ambiente configuradas (ex.: `OPENAI_API_KEY`, `TAVILY_API_KEY`, etc.)

## Execução

```bash
uv run python 0_llm_call.py
uv run python 1_1_researcher.py
uv run python projetos/main.py
```

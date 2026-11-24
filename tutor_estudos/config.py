"""Configurações do módulo, lidas do arquivo .env."""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

RAIZ = Path(__file__).resolve().parent.parent


def _caminho(variavel: str, padrao: str) -> Path:
    valor = Path(os.getenv(variavel, padrao))
    return valor if valor.is_absolute() else RAIZ / valor


PASTA_ENTRADAS = _caminho("PASTA_ENTRADAS", "dados/exemplos")
PASTA_SAIDA = _caminho("PASTA_SAIDA", "saida")
ARQUIVO_DB = _caminho("ARQUIVO_DB", "tmp/tutor_estudos.db")
MODELO_ID = os.getenv("MODELO_ID", "gpt-4o-mini")
TIMEOUT_SANDBOX = int(os.getenv("TIMEOUT_SANDBOX", "5"))


def criar_modelo():
    """Modelo de linguagem usado por todos os agentes."""
    from agno.models.openai import OpenAIChat

    return OpenAIChat(id=MODELO_ID)


def criar_db():
    """Banco SQLite que guarda sessões, histórico e memórias dos agentes."""
    from agno.db.sqlite import SqliteDb

    ARQUIVO_DB.parent.mkdir(parents=True, exist_ok=True)
    return SqliteDb(db_file=str(ARQUIVO_DB))

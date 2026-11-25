"""Leitura, validação e gravação dos documentos JSON do módulo."""

import json
from pathlib import Path

from pydantic import BaseModel, ValidationError

from tutor_estudos.config import PASTA_ENTRADAS, PASTA_SAIDA
from tutor_estudos.contratos import Curriculo, DocumentoLacunas, PlanoEstudos


def carregar_json(caminho: Path | str, contrato: type[BaseModel]) -> BaseModel:
    """Lê um arquivo JSON e valida com o contrato; lança ValidationError se inválido."""
    dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
    return contrato.model_validate(dados)


def gravar_json(caminho: Path | str, documento: BaseModel) -> Path:
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(documento.model_dump_json(indent=2), encoding="utf-8")
    return caminho


def pasta_saida(formando_id: str) -> Path:
    return PASTA_SAIDA / formando_id


def carregar_entradas(formando_id: str, pasta: Path | None = None) -> tuple[Curriculo, DocumentoLacunas]:
    base = (pasta or PASTA_ENTRADAS) / formando_id
    curriculo = carregar_json(base / "curriculo.json", Curriculo)
    lacunas = carregar_json(base / "lacunas.json", DocumentoLacunas)
    if curriculo.formando_id != lacunas.formando_id:
        raise ValueError("currículo e lacunas são de formandos diferentes")
    return curriculo, lacunas


# ---------------------------------------------------------------- tools dos agentes

def ler_entradas_formando(formando_id: str) -> str:
    """Lê o currículo e as lacunas do formando (entradas do módulo).

    Args:
        formando_id: identificador do formando, por exemplo formando_01.

    Returns:
        JSON com curriculo e lacunas, ou uma mensagem de erro.
    """
    try:
        curriculo, lacunas = carregar_entradas(formando_id)
    except (FileNotFoundError, ValidationError, ValueError) as erro:
        return f"Erro ao ler as entradas de {formando_id}: {erro}"
    return json.dumps(
        {"curriculo": curriculo.model_dump(), "lacunas": lacunas.model_dump()}, ensure_ascii=False
    )


def ler_plano(formando_id: str) -> str:
    """Lê o plano de estudos atual do formando.

    Args:
        formando_id: identificador do formando.

    Returns:
        O plano em JSON, ou um aviso de que ainda não existe plano.
    """
    caminho = pasta_saida(formando_id) / "plano_estudos.json"
    if not caminho.exists():
        return f"O formando {formando_id} ainda não tem plano de estudos."
    return caminho.read_text(encoding="utf-8")


def salvar_plano(formando_id: str, plano_json: str) -> str:
    """Valida e grava um plano de estudos novo ou ajustado.

    Args:
        formando_id: identificador do formando.
        plano_json: plano completo em JSON, no formato do contrato PlanoEstudos.

    Returns:
        Confirmação com o caminho do arquivo ou a lista de erros de validação.
    """
    try:
        plano = PlanoEstudos.model_validate_json(plano_json)
    except ValidationError as erro:
        return f"Plano inválido, corrija e tente de novo: {erro}"
    if plano.formando_id != formando_id:
        return "Plano inválido: formando_id não confere."
    caminho = gravar_json(pasta_saida(formando_id) / "plano_estudos.json", plano)
    return f"Plano salvo em {caminho}"

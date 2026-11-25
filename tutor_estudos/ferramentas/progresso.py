"""Registro de progresso do formando (saída do módulo)."""

from datetime import date, datetime
from typing import Literal

from tutor_estudos.contratos import (
    Evidencia,
    HabilidadeAdquirida,
    RegistroProgresso,
    ResultadoExercicio,
)
from tutor_estudos.ferramentas.arquivos import carregar_json, gravar_json, pasta_saida


def _caminho(formando_id: str):
    return pasta_saida(formando_id) / "progresso.json"


def carregar_progresso(formando_id: str) -> RegistroProgresso:
    caminho = _caminho(formando_id)
    if caminho.exists():
        return carregar_json(caminho, RegistroProgresso)
    return RegistroProgresso(formando_id=formando_id, atualizado_em=_agora())


def _salvar(registro: RegistroProgresso) -> None:
    registro.atualizado_em = _agora()
    RegistroProgresso.model_validate(registro.model_dump())  # garante o contrato
    gravar_json(_caminho(registro.formando_id), registro)


def _agora() -> str:
    return datetime.now().isoformat(timespec="seconds")


# ---------------------------------------------------------------- tools dos agentes

def registrar_exercicio(
    formando_id: str, habilidade: str, enunciado: str, nota: float, aprovado: bool, feedback: str
) -> str:
    """Registra o resultado de um exercício corrigido.

    Args:
        formando_id: identificador do formando.
        habilidade: habilidade trabalhada no exercício.
        enunciado: enunciado resumido do exercício.
        nota: nota de 0 a 10.
        aprovado: True se o formando atingiu o objetivo.
        feedback: comentário de correção dado ao formando.
    """
    registro = carregar_progresso(formando_id)
    registro.exercicios.append(
        ResultadoExercicio(
            habilidade=habilidade, enunciado=enunciado, nota=nota, aprovado=aprovado,
            feedback=feedback, data=date.today().isoformat(),
        )
    )
    _salvar(registro)
    return f"Exercício registrado ({len(registro.exercicios)} no total)."


def registrar_habilidade(
    formando_id: str,
    habilidade: str,
    nivel: Literal["basico", "intermediario", "avancado"],
    evidencia: str,
    nota: float,
    tipo_evidencia: Literal["exercicio_codigo", "exercicio_teorico", "projeto"] = "exercicio_codigo",
) -> str:
    """Registra uma habilidade adquirida, sempre com a evidência que a comprova.

    Só use depois que o formando foi aprovado em exercícios da habilidade.

    Args:
        formando_id: identificador do formando.
        habilidade: nome da habilidade.
        nivel: nível alcançado.
        evidencia: descrição do exercício ou projeto que comprova a habilidade.
        nota: nota obtida na evidência (0 a 10).
        tipo_evidencia: exercicio_codigo, exercicio_teorico ou projeto.
    """
    registro = carregar_progresso(formando_id)
    nova = Evidencia(tipo=tipo_evidencia, descricao=evidencia, nota=nota, data=date.today().isoformat())
    for item in registro.habilidades_adquiridas:
        if item.habilidade.lower() == habilidade.lower():
            item.nivel = nivel
            item.evidencias.append(nova)
            break
    else:
        registro.habilidades_adquiridas.append(
            HabilidadeAdquirida(habilidade=habilidade, nivel=nivel, evidencias=[nova])
        )
    _salvar(registro)
    return f"Habilidade '{habilidade}' registrada no nível {nivel}."


def registrar_ajuste_plano(formando_id: str, descricao: str) -> str:
    """Anota um ajuste feito no plano de estudos por causa do desempenho do formando.

    Args:
        formando_id: identificador do formando.
        descricao: o que mudou no plano e por quê.
    """
    registro = carregar_progresso(formando_id)
    registro.ajustes_plano.append(f"{date.today().isoformat()}: {descricao}")
    _salvar(registro)
    return "Ajuste registrado."


def consultar_progresso(formando_id: str) -> str:
    """Mostra o registro de progresso atual do formando em JSON.

    Args:
        formando_id: identificador do formando.
    """
    return carregar_progresso(formando_id).model_dump_json(indent=2)

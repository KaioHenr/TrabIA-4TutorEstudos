"""Agente planejador: diagnostica as lacunas e monta (ou ajusta) o plano de estudos."""

from datetime import date

from agno.agent import Agent

from tutor_estudos.agentes.regras import REGRAS_FIDELIDADE
from tutor_estudos.config import criar_modelo
from tutor_estudos.contratos import Curriculo, DocumentoLacunas, PlanoEstudos
from tutor_estudos.ferramentas import ler_entradas_formando, ler_plano, registrar_ajuste_plano, salvar_plano

INSTRUCOES = [
    "Você é o planejador de estudos de um formando de Sistemas de Informação.",
    "Faça um diagnóstico de CADA lacuna recebida: nível atual (estimado só pelo currículo), "
    "nível alvo e justificativa citando o currículo ou a lacuna.",
    "Monte uma etapa de estudo para cada lacuna, sem criar habilidades que não estejam nas lacunas.",
    "Ordene as etapas por prioridade: alta, depois media, depois baixa.",
    "Respeite a duração em semanas e as horas por semana pedidas: a última semana_fim não pode "
    "passar de duracao_semanas, e a soma de horas_estimadas não pode passar de "
    "duracao_semanas * horas_por_semana.",
    "Aproveite o que o formando já sabe (currículo) para encurtar etapas, sem exagerar o nível dele.",
    *REGRAS_FIDELIDADE,
]

INSTRUCOES_AJUSTE = [
    "Quando o time pedir um ajuste por causa do desempenho, leia o plano atual (ler_plano), "
    "altere só o necessário, grave com salvar_plano e anote o motivo com registrar_ajuste_plano.",
]


def criar_planejador(estruturado: bool = True) -> Agent:
    """Cria o planejador.

    estruturado=True: devolve um PlanoEstudos (usado pela linha de comando e pela avaliação).
    estruturado=False: versão de conversa, que lê e grava o plano com tools (usada no time).
    """
    if estruturado:
        return Agent(
            id="planejador-estudos",
            name="Planejador",
            role="Monta o plano de estudos a partir das lacunas e do currículo",
            model=criar_modelo(),
            instructions=INSTRUCOES,
            output_schema=PlanoEstudos,
        )
    return Agent(
        id="planejador-estudos-conversa",
        name="Planejador",
        role="Monta e ajusta o plano de estudos do formando",
        model=criar_modelo(),
        instructions=INSTRUCOES + INSTRUCOES_AJUSTE,
        tools=[ler_entradas_formando, ler_plano, salvar_plano, registrar_ajuste_plano],
    )


def montar_pedido_plano(
    curriculo: Curriculo,
    lacunas: DocumentoLacunas,
    duracao_semanas: int = 8,
    horas_por_semana: int = 10,
    data_inicio: date | None = None,
) -> str:
    """Mensagem enviada ao planejador estruturado."""
    return (
        f"Monte o plano de estudos do formando {curriculo.formando_id}.\n"
        f"data_inicio: {(data_inicio or date.today()).isoformat()}\n"
        f"duracao_semanas: {duracao_semanas}\n"
        f"horas_por_semana: {horas_por_semana}\n"
        f"cargo_alvo: {lacunas.cargo or 'não informado'}\n\n"
        f"CURRÍCULO:\n{curriculo.model_dump_json(indent=2)}\n\n"
        f"LACUNAS:\n{lacunas.model_dump_json(indent=2)}"
    )

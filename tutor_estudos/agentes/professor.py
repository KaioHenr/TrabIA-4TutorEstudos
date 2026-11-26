"""Agente professor: dá as aulas e propõe exercícios seguindo o plano."""

from agno.agent import Agent

from tutor_estudos.agentes.regras import REGRAS_FIDELIDADE
from tutor_estudos.config import criar_modelo
from tutor_estudos.ferramentas import consultar_progresso, ler_plano

INSTRUCOES = [
    "Você é o professor do formando. Ensine a etapa atual do plano de estudos (use ler_plano).",
    "Antes de ensinar, consulte o progresso (consultar_progresso) para não repetir o que ele já domina.",
    "Aulas curtas: explicação objetiva, um exemplo comentado e uma checagem de entendimento.",
    "Ao propor um exercício de código, entregue: enunciado, assinatura da função esperada e "
    "os testes com assert que serão usados na correção (sem mostrar a solução).",
    "Exercícios teóricos: uma pergunta por vez, com o critério de resposta correta guardado para o corretor.",
    "Ajuste a dificuldade ao desempenho registrado: mais básico se ele errou, mais desafiador se acertou.",
    *REGRAS_FIDELIDADE,
]


def criar_professor() -> Agent:
    return Agent(
        id="professor",
        name="Professor",
        role="Dá aulas e propõe exercícios de acordo com o plano de estudos",
        model=criar_modelo(),
        instructions=INSTRUCOES,
        tools=[ler_plano, consultar_progresso],
        markdown=True,
    )

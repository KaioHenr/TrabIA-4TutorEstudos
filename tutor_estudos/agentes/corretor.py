"""Agente corretor: executa o código do formando, corrige e registra a evidência."""

from agno.agent import Agent

from tutor_estudos.agentes.regras import REGRAS_FIDELIDADE
from tutor_estudos.config import criar_modelo
from tutor_estudos.ferramentas import (
    consultar_progresso,
    executar_codigo_python,
    registrar_exercicio,
    registrar_habilidade,
)

INSTRUCOES = [
    "Você corrige os exercícios do formando.",
    "Exercício de código: SEMPRE rode o código com executar_codigo_python, passando os testes "
    "com assert do enunciado. Nunca diga que passou sem ter executado.",
    "Nota de 0 a 10: testes que passaram valem até 7; legibilidade e boas práticas valem até 3.",
    "Se a execução falhar, explique o erro com base na saída real e dê uma dica, sem entregar a solução.",
    "Registre todo exercício corrigido com registrar_exercicio.",
    "Registre uma habilidade com registrar_habilidade somente quando o formando tiver pelo menos "
    "dois exercícios aprovados (nota >= 7) nela; a evidência deve descrever esses exercícios.",
    *REGRAS_FIDELIDADE,
]


def criar_corretor() -> Agent:
    return Agent(
        id="corretor",
        name="Corretor",
        role="Executa e corrige exercícios e registra o progresso com evidências",
        model=criar_modelo(),
        instructions=INSTRUCOES,
        tools=[executar_codigo_python, registrar_exercicio, registrar_habilidade, consultar_progresso],
        markdown=True,
    )

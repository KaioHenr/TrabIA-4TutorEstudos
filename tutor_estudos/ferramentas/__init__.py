"""Ferramentas (tools) usadas pelos agentes."""

from tutor_estudos.ferramentas.arquivos import ler_entradas_formando, ler_plano, salvar_plano
from tutor_estudos.ferramentas.progresso import (
    consultar_progresso,
    registrar_ajuste_plano,
    registrar_exercicio,
    registrar_habilidade,
)
from tutor_estudos.ferramentas.sandbox import executar_codigo_python

__all__ = [
    "consultar_progresso",
    "executar_codigo_python",
    "ler_entradas_formando",
    "ler_plano",
    "registrar_ajuste_plano",
    "registrar_exercicio",
    "registrar_habilidade",
    "salvar_plano",
]

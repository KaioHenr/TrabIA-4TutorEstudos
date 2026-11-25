"""Execução isolada do código Python enviado pelo formando.

O código roda em um processo separado, em modo isolado (-I), dentro de uma pasta
temporária, sem as variáveis de ambiente do sistema (a chave da API não vaza) e com
tempo máximo. Imports perigosos são bloqueados antes da execução.
"""

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from tutor_estudos.config import TIMEOUT_SANDBOX

LIMITE_SAIDA = 4000
MODULOS_BLOQUEADOS = ("os", "subprocess", "shutil", "socket", "ctypes", "multiprocessing", "requests", "urllib")
_PADRAO_IMPORT = re.compile(
    r"^\s*(?:import|from)\s+(" + "|".join(MODULOS_BLOQUEADOS) + r")\b", re.MULTILINE
)
_CHAMADAS_BLOQUEADAS = ("__import__", "eval(", "exec(", "open(")


def verificar_codigo(codigo: str) -> str | None:
    """Retorna o motivo do bloqueio ou None se o código pode rodar."""
    encontrado = _PADRAO_IMPORT.search(codigo)
    if encontrado:
        return f"import bloqueado no ambiente de exercícios: {encontrado.group(1)}"
    for chamada in _CHAMADAS_BLOQUEADAS:
        if chamada in codigo:
            return f"chamada bloqueada no ambiente de exercícios: {chamada.rstrip('(')}"
    return None


def executar(codigo: str, testes: str = "", timeout: int | None = None) -> dict:
    """Executa o código (e os testes com assert, se houver) e devolve o resultado."""
    motivo = verificar_codigo(codigo)
    if motivo:
        return {"status": "bloqueado", "passou": False, "saida": "", "erro": motivo}

    programa = codigo + ("\n\n# ---- testes ----\n" + testes if testes.strip() else "")
    with tempfile.TemporaryDirectory(prefix="tutor_sandbox_") as pasta:
        arquivo = Path(pasta) / "exercicio.py"
        arquivo.write_text(programa, encoding="utf-8")
        try:
            processo = subprocess.run(
                [sys.executable, "-I", str(arquivo)],
                cwd=pasta,
                capture_output=True,
                text=True,
                timeout=timeout or TIMEOUT_SANDBOX,
                # Sem as variáveis do sistema: a chave da API não chega ao código do formando.
                # SYSTEMROOT só é necessário para o Python iniciar no Windows.
                env={"PYTHONIOENCODING": "utf-8", "SYSTEMROOT": os.environ.get("SYSTEMROOT", "")},
            )
        except subprocess.TimeoutExpired:
            return {
                "status": "tempo_esgotado",
                "passou": False,
                "saida": "",
                "erro": f"o código passou de {timeout or TIMEOUT_SANDBOX}s (laço infinito?)",
            }

    passou = processo.returncode == 0
    return {
        "status": "ok" if passou else "erro",
        "passou": passou,
        "saida": processo.stdout[-LIMITE_SAIDA:],
        "erro": processo.stderr[-LIMITE_SAIDA:],
    }


def executar_codigo_python(codigo: str, testes: str = "") -> str:
    """Executa código Python do formando em ambiente isolado e informa se os testes passaram.

    Args:
        codigo: código Python escrito pelo formando.
        testes: comandos assert que verificam a solução (opcional).

    Returns:
        JSON com status (ok, erro, bloqueado ou tempo_esgotado), passou, saida e erro.
    """
    return json.dumps(executar(codigo, testes), ensure_ascii=False)

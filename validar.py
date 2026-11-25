"""Valida um arquivo JSON contra um dos contratos do módulo.

Uso: python validar.py <curriculo|lacunas|plano|progresso> <arquivo.json>
"""

import sys

from pydantic import ValidationError

from tutor_estudos.contratos import CONTRATOS
from tutor_estudos.ferramentas.arquivos import carregar_json


def main() -> int:
    if len(sys.argv) != 3 or sys.argv[1] not in CONTRATOS:
        print(__doc__)
        return 2
    try:
        carregar_json(sys.argv[2], CONTRATOS[sys.argv[1]])
    except (FileNotFoundError, ValidationError, ValueError) as erro:
        print(f"INVÁLIDO: {erro}")
        return 1
    print("VÁLIDO")
    return 0


if __name__ == "__main__":
    sys.exit(main())

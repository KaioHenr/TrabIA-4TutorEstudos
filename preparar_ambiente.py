"""Prepara o ambiente do Módulo 4 (Tutor de estudos) de uma vez.

Uso, na raiz do repositório (com qualquer Python 3.10+ instalado):

    python preparar_ambiente.py                       # kit em ../kit-ecossistema, modelo do Groq
    python preparar_ambiente.py --kit C:/caminho/kit  # kit em outro lugar
    python preparar_ambiente.py --ollama              # também prepara o modelo local (Ollama)
    python preparar_ambiente.py --sem-testes          # pula o pytest no final

O que ele faz:
  1. confere a versão do Python e o kit;
  2. cria o ambiente virtual .venv (se ainda não existir);
  3. instala o pacote de contratos do kit e este projeto (com Groq, Ollama e testes);
  4. cria o .env a partir do .env.exemplo (se ainda não existir);
  5. confere o modelo de MODELO_LLM e a chave do provedor (sem mostrá-la); com --ollama,
     instala o Ollama (usando o OllamaSetup.exe, se ele estiver na pasta do repositório ou na de cima),
     abre o Ollama, baixa o modelo e oferece trocar o MODELO_LLM do .env para ele;
  6. roda os testes automatizados e mostra os próximos comandos.

Pode rodar de novo quantas vezes quiser: o que já está pronto é reaproveitado.
"""

from __future__ import annotations  # permite chegar à mensagem de versão em Pythons antigos

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request
import venv
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
VENV = RAIZ / ".venv"
WINDOWS = os.name == "nt"
PY_VENV = VENV / ("Scripts/python.exe" if WINDOWS else "bin/python")
ATIVAR = r".venv\Scripts\activate" if WINDOWS else "source .venv/bin/activate"

CHAVES = {"groq": "GROQ_API_KEY", "anthropic": "ANTHROPIC_API_KEY", "openai": "OPENAI_API_KEY",
          "google": "GOOGLE_API_KEY", "gemini": "GOOGLE_API_KEY"}

OLLAMA_URL = "http://localhost:11434"
OLLAMA_MODELO_PADRAO = "qwen2.5:7b"
OLLAMA_DOWNLOAD = "https://ollama.com/download"
INSTALADOR_OLLAMA = "OllamaSetup.exe"


def etapa(n: int, texto: str) -> None:
    print(f"\n[{n}/6] {texto}")


def ok(texto: str) -> None:
    print(f"   OK  {texto}")


def aviso(texto: str, dica: str = "") -> None:
    print(f"   AVISO  {texto}")
    if dica:
        print(f"          {dica}")


def falha(texto: str, dica: str = "") -> None:
    print(f"   ERRO  {texto}")
    if dica:
        print(f"         {dica}")
    sys.exit(1)


def perguntar(texto: str, sim_automatico: bool) -> bool:
    """Pergunta sim/não. Com --sim (ou sem terminal interativo) responde sozinho."""
    if sim_automatico:
        print(f"   {texto} [s/N] s (--sim)")
        return True
    try:
        resposta = input(f"   {texto} [s/N] ")
    except EOFError:
        return False
    return resposta.strip().lower() in {"s", "sim", "y", "yes"}


def rodar(*args: str) -> None:
    resultado = subprocess.run([str(PY_VENV), "-m", *args], cwd=RAIZ)
    if resultado.returncode != 0:
        falha(f"o comando 'python -m {' '.join(args)}' falhou (veja a mensagem acima).",
              "Confira a internet e rode este script de novo.")


def ler_env(caminho: Path) -> dict:
    return ler_env_texto(caminho.read_text(encoding="utf-8"))


def ler_env_texto(texto: str) -> dict:
    valores = {}
    for linha in texto.splitlines():
        linha = linha.strip()
        if linha and not linha.startswith("#") and "=" in linha:
            chave, valor = linha.split("=", 1)
            valores[chave.strip()] = valor.strip().strip('"').strip("'")
    return valores


def trocar_modelo_env(texto: str, novo: str) -> str:
    """Troca a linha ativa de MODELO_LLM, deixando a anterior comentada logo acima."""
    linhas = texto.splitlines()
    for i, linha in enumerate(linhas):
        if re.match(r"\s*MODELO_LLM\s*=", linha):
            if linha.split("=", 1)[1].strip() == novo:
                return texto
            linhas[i:i + 1] = [f"# {linha.strip()}   (anterior)", f"MODELO_LLM={novo}"]
            break
    else:
        linhas.insert(0, f"MODELO_LLM={novo}")
    return "\n".join(linhas) + "\n"


# ---------------------------------------------------------------- Ollama

def achar_ollama() -> Path | None:
    """Caminho do executável do Ollama, se ele estiver instalado."""
    no_path = shutil.which("ollama")
    if no_path:
        return Path(no_path)
    candidatos = []
    if WINDOWS:
        candidatos.append(Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "Ollama" / "ollama.exe")
    else:
        candidatos += [Path("/usr/local/bin/ollama"), Path("/usr/bin/ollama"),
                       Path("/Applications/Ollama.app/Contents/Resources/ollama")]
    return next((c for c in candidatos if c.is_file()), None)


def achar_instalador(pastas: list[Path]) -> Path | None:
    """Procura o OllamaSetup.exe nas pastas dadas (o .exe não vai para o Git)."""
    return next((p / INSTALADOR_OLLAMA for p in pastas if (p / INSTALADOR_OLLAMA).is_file()), None)


def modelos_ollama() -> list[str] | None:
    """Modelos já baixados, ou None se o Ollama não estiver respondendo."""
    try:
        with urllib.request.urlopen(f"{OLLAMA_URL}/api/tags", timeout=3) as resposta:
            return [m["name"] for m in json.load(resposta).get("models", [])]
    except (OSError, ValueError):
        return None


def modelo_baixado(nome: str, baixados: list[str]) -> bool:
    return any(b == nome or b == f"{nome}:latest" for b in baixados)


def esperar_ollama(segundos: int = 30) -> list[str] | None:
    fim = time.time() + segundos
    while time.time() < fim:
        baixados = modelos_ollama()
        if baixados is not None:
            return baixados
        time.sleep(1)
    return None


def instalar_ollama(sim: bool) -> Path | None:
    instalador = achar_instalador([RAIZ, RAIZ.parent])
    if instalador is None:
        aviso("o Ollama não está instalado e o OllamaSetup.exe não foi encontrado nesta pasta nem na de cima.",
              f"Baixe em {OLLAMA_DOWNLOAD}, instale e rode este script de novo com --ollama.")
        return None
    if not WINDOWS:
        aviso(f"{INSTALADOR_OLLAMA} é o instalador do Windows.", f"No Mac/Linux, instale por {OLLAMA_DOWNLOAD}.")
        return None
    tamanho = instalador.stat().st_size / 1024 ** 3
    if not perguntar(f"Instalar o Ollama usando {instalador} ({tamanho:.1f} GB)?", sim):
        aviso("instalação do Ollama pulada.")
        return None
    print("   Abrindo o instalador; conclua a instalação na janela que abrir...")
    subprocess.run([str(instalador)])
    executavel = achar_ollama()
    if executavel is None:
        aviso("o instalador terminou, mas o Ollama não foi encontrado.",
              "Se a instalação foi cancelada, rode este script de novo com --ollama.")
        return None
    ok(f"Ollama instalado em {executavel}")
    return executavel


def preparar_ollama(modelo: str, env: Path, sim: bool) -> bool:
    """Garante Ollama instalado, aberto e com o modelo baixado; oferece trocar o .env."""
    executavel = achar_ollama() or instalar_ollama(sim)
    if executavel is None:
        return False
    ok(f"Ollama encontrado ({executavel})")

    baixados = modelos_ollama()
    if baixados is None:
        print("   Abrindo o Ollama...")
        opcoes = {"creationflags": subprocess.CREATE_NO_WINDOW | subprocess.DETACHED_PROCESS} if WINDOWS else {"start_new_session": True}
        subprocess.Popen([str(executavel), "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **opcoes)
        baixados = esperar_ollama()
        if baixados is None:
            aviso(f"o Ollama não respondeu em {OLLAMA_URL}.", "Abra o aplicativo Ollama pelo menu Iniciar e rode de novo.")
            return False
    ok(f"Ollama respondendo em {OLLAMA_URL}")

    if modelo_baixado(modelo, baixados):
        ok(f"modelo {modelo} já baixado")
    else:
        print(f"   Baixando o modelo {modelo} (alguns GB na primeira vez)...")
        if subprocess.run([str(executavel), "pull", modelo]).returncode != 0:
            aviso(f"não foi possível baixar {modelo}.", f"Confira a internet e rode: ollama pull {modelo}")
            return False
        ok(f"modelo {modelo} baixado")

    alvo = f"ollama:{modelo}"
    if ler_env(env).get("MODELO_LLM") == alvo:
        ok(f"o .env já usa {alvo}")
    elif perguntar(f"Trocar MODELO_LLM no .env para {alvo}? (a linha atual fica comentada)", sim):
        env.write_text(trocar_modelo_env(env.read_text(encoding="utf-8"), alvo), encoding="utf-8")
        ok(f".env agora usa {alvo}")
    else:
        print(f"   Para usar depois, troque no .env: MODELO_LLM={alvo}")
    return True


def verificar_ollama(nome_modelo: str) -> bool:
    """Sem --ollama: só confere se o Ollama está aberto e com o modelo baixado."""
    baixados = modelos_ollama()
    if baixados is None:
        aviso(f"o Ollama não respondeu em {OLLAMA_URL}.",
              "Rode este script com --ollama para instalar e abrir, ou troque MODELO_LLM no .env para groq:openai/gpt-oss-120b.")
        return False
    if not modelo_baixado(nome_modelo, baixados):
        aviso(f"o Ollama está aberto, mas o modelo {nome_modelo} não foi baixado.",
              f"Rode: ollama pull {nome_modelo}  (ou este script com --ollama --modelo-ollama {nome_modelo})")
        return False
    ok(f"ollama:{nome_modelo} (local, aberto e com o modelo baixado)")
    return True


# ---------------------------------------------------------------- principal

def main() -> None:
    sys.stdout.reconfigure(line_buffering=True)
    parser = argparse.ArgumentParser(description="Prepara o ambiente do Tutor de estudos.")
    parser.add_argument("--kit", type=Path, default=RAIZ.parent / "kit-ecossistema", help="pasta do kit do trabalho")
    parser.add_argument("--ollama", action="store_true",
                        help="instala/abre o Ollama, baixa o modelo local e oferece usá-lo no .env")
    parser.add_argument("--modelo-ollama", default=OLLAMA_MODELO_PADRAO, help=f"modelo local (padrão: {OLLAMA_MODELO_PADRAO})")
    parser.add_argument("--sim", action="store_true", help="responde 'sim' às perguntas (instalar, trocar o .env)")
    parser.add_argument("--sem-testes", action="store_true", help="não roda o pytest no final")
    args = parser.parse_args()
    kit = args.kit.resolve()

    etapa(1, "Versão do Python e kit")
    if sys.version_info < (3, 10):
        falha(f"Python {sys.version.split()[0]} encontrado; é preciso 3.10 ou mais novo.", "Instale em https://www.python.org/downloads/")
    ok(f"Python {sys.version.split()[0]}")
    if not (kit / "contratos" / "pyproject.toml").exists():
        falha(f"kit não encontrado em {kit}",
              "Coloque a pasta kit-ecossistema ao lado deste repositório ou use --kit CAMINHO.")
    ok(f"kit em {kit}")

    etapa(2, "Ambiente virtual (.venv)")
    if PY_VENV.exists():
        ok("já existe, reaproveitando")
    else:
        venv.create(VENV, with_pip=True)
        ok("criado")

    etapa(3, "Dependências (pode levar alguns minutos na primeira vez)")
    rodar("pip", "install", "-q", "--upgrade", "pip")
    rodar("pip", "install", "-q", "-e", f"{kit / 'contratos'}[entrega]")
    ok("pacote de contratos do kit (carreira-validar, carreira-verificar, carreira-checar-entrega)")
    rodar("pip", "install", "-q", "-e", ".[groq,ollama,testes]")
    ok("projeto tutor_estudos, Agno, Groq, Ollama e pytest")

    etapa(4, "Arquivo .env")
    env = RAIZ / ".env"
    if env.exists():
        ok(".env já existe, mantido como está")
    else:
        shutil.copyfile(RAIZ / ".env.exemplo", env)
        ok(".env criado a partir do .env.exemplo")

    etapa(5, "Modelo de linguagem e chave" + (" (com Ollama local)" if args.ollama else ""))
    if args.ollama:
        preparar_ollama(args.modelo_ollama, env, args.sim)
    valores = ler_env(env)
    modelo = valores.get("MODELO_LLM", "")
    provedor = modelo.split(":", 1)[0].lower()
    chave_ok = True
    if not modelo:
        aviso("MODELO_LLM está vazio no .env (ex.: groq:openai/gpt-oss-120b).")
        chave_ok = False
    elif provedor == "ollama":
        chave_ok = verificar_ollama(modelo.split(":", 1)[1])
    elif provedor in CHAVES:
        nome = CHAVES[provedor]
        if valores.get(nome):
            ok(f"{modelo}; {nome} preenchida")
        else:
            aviso(f"{nome} está vazia no .env. Sem ela, só os testes sem modelo funcionam.",
                  "Crie uma chave gratuita em https://console.groq.com/keys e cole no .env." if provedor == "groq"
                  else "Ou rode este script com --ollama para usar um modelo local, sem chave.")
            chave_ok = False
    else:
        ok(f"{modelo} (confira a variável de chave desse provedor no .env)")

    etapa(6, "Testes automatizados")
    if args.sem_testes:
        ok("pulados (--sem-testes)")
    else:
        rodar("pytest", "-q")
        ok("todos os testes passaram")

    kit_rel = os.path.relpath(kit, RAIZ).replace("\\", "/")
    if kit_rel.startswith("../.."):  # kit longe do repositório: caminho completo fica mais legível
        kit_rel = kit.as_posix()
    print("\n" + "=" * 70)
    print("Ambiente pronto." + ("" if chave_ok else " Falta só resolver o AVISO da etapa 5 para usar o modelo."))
    print("=" * 70)
    print(f"\nAtive o ambiente em cada terminal novo:\n   {ATIVAR}\n")
    print("Comandos úteis:")
    print(f"   python -m tutor_estudos simular --roteiro casos_teste/roteiros/f01.json --kit {kit_rel} --saida-dir saidas/f01")
    print(f"   python -m tutor_estudos conversar --entrada {kit_rel}/exemplos/f01/lacunas.json {kit_rel}/exemplos/f01/curriculo.json --saida-dir saidas/teste")
    print("   python -m tutor_estudos servir          (depois abra http://localhost:7777/docs)")
    print(f"   python casos_teste/executar_casos.py --kit {kit_rel} --sem-llm")
    print(f"   carreira-checar-entrega tutor_estudos --kit {kit_rel}")
    print("   python preparar_ambiente.py --ollama   (modelo local, sem chave e sem limite de tokens)")


if __name__ == "__main__":
    main()

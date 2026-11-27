"""Partes do preparar_ambiente.py que não dependem de rede nem de instalar nada."""

import importlib.util
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("preparar_ambiente", RAIZ / "preparar_ambiente.py")
pa = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pa)


def test_trocar_modelo_comenta_a_linha_anterior():
    texto = "# comentario\nMODELO_LLM=groq:openai/gpt-oss-120b\nGROQ_API_KEY=abc\n# MODELO_LLM=ollama:x\n"
    novo = pa.trocar_modelo_env(texto, "ollama:qwen2.5:7b")
    linhas = novo.splitlines()
    assert "MODELO_LLM=ollama:qwen2.5:7b" in linhas
    assert "# MODELO_LLM=groq:openai/gpt-oss-120b   (anterior)" in linhas
    assert "GROQ_API_KEY=abc" in linhas  # a chave não é tocada
    assert pa.ler_env_texto(novo)["MODELO_LLM"] == "ollama:qwen2.5:7b"


def test_trocar_modelo_igual_nao_muda_e_sem_linha_acrescenta():
    texto = "MODELO_LLM=ollama:qwen2.5:7b\n"
    assert pa.trocar_modelo_env(texto, "ollama:qwen2.5:7b") == texto
    assert pa.trocar_modelo_env("PORTA=7777\n", "ollama:qwen2.5:7b").startswith("MODELO_LLM=ollama:qwen2.5:7b\n")


def test_achar_instalador_procura_nas_pastas_em_ordem(tmp_path):
    vazia, com_exe = tmp_path / "repo", tmp_path / "pai"
    vazia.mkdir()
    com_exe.mkdir()
    assert pa.achar_instalador([vazia, com_exe]) is None
    (com_exe / "OllamaSetup.exe").write_bytes(b"x")
    assert pa.achar_instalador([vazia, com_exe]) == com_exe / "OllamaSetup.exe"


def test_modelo_baixado_aceita_tag_latest():
    assert pa.modelo_baixado("qwen2.5:7b", ["qwen2.5:7b"])
    assert pa.modelo_baixado("llama3.2", ["llama3.2:latest"])
    assert not pa.modelo_baixado("qwen2.5:7b", ["qwen2.5:14b"])

"""Erro do provedor do modelo deve interromper a execução, não virar resposta do tutor."""

from types import SimpleNamespace

import pytest
from agno.run.base import RunStatus

from tutor_estudos import cli
from tutor_estudos.servico import ErroModelo, _checar


def test_checar_interrompe_quando_o_provedor_falha():
    erro = SimpleNamespace(status=RunStatus.error, content='{"error": "model_not_found"}')
    with pytest.raises(ErroModelo, match="model_not_found"):
        _checar(erro)
    ok = SimpleNamespace(status=RunStatus.completed, content="Olá!")
    assert _checar(ok) is ok


def test_cli_mostra_mensagem_curta_para_erro_do_modelo(monkeypatch, capsys, tmp_path):
    def falhar(args):
        raise ErroModelo("The model `x` does not exist")

    monkeypatch.setitem(cli.__dict__, "cmd_servir", falhar)
    assert cli.main(["servir"]) == 4
    assert "Confira MODELO_LLM" in capsys.readouterr().err

"""Servidor AgentOS do Módulo 4, com o Time de agentes e as rotas do contrato."""

from agno.os import AgentOS
from fastapi import FastAPI, HTTPException

from .modelos import EntradaContrato, SaidaContrato, SessaoIniciada
from .servico import ErroFidelidade, ErroModelo, ServicoTutor, SessaoInexistente


def criar_agent_os(servico: ServicoTutor, telemetria: bool = False) -> AgentOS:
    base = FastAPI(title="Módulo 4: Tutor de estudos", version="0.1.0")

    @base.post("/contrato/iniciar", response_model=SessaoIniciada, tags=["Contrato"])
    def iniciar(entrada: EntradaContrato) -> SessaoIniciada:
        try:
            id_sessao, mensagem = servico.iniciar(entrada.lacunas, entrada.curriculo)
        except ErroModelo as e:
            raise HTTPException(status_code=502, detail={"erro": "modelo", "mensagem": str(e)})
        return SessaoIniciada(id_sessao=id_sessao, mensagem=mensagem)

    @base.get("/contrato/resultado/{id_sessao}", response_model=SaidaContrato, tags=["Contrato"])
    def resultado(id_sessao: str) -> SaidaContrato:
        try:
            plano, progresso = servico.resultado(id_sessao)
        except SessaoInexistente:
            raise HTTPException(
                status_code=404,
                detail="Sessão não encontrada ou não iniciada por /contrato/iniciar.",
            )
        except ErroModelo as e:
            raise HTTPException(status_code=502, detail={"erro": "modelo", "mensagem": str(e)})
        except ErroFidelidade as e:
            raise HTTPException(
                status_code=422,
                detail={"erro": "fidelidade", "problemas": e.problemas},
            )
        return SaidaContrato(plano_estudos=plano, registro_progresso=progresso)

    return AgentOS(
        id="tutor-estudos",
        name="Módulo 4: Tutor de estudos",
        db=servico.time.db,
        teams=[servico.time],
        agents=[servico.planejador, servico.professor, servico.avaliador],
        base_app=base,
        telemetry=telemetria,
    )

"""Contratos de dados (formatos JSON) do Tutor de Estudos.

Entradas: currículo (módulo 2) e lacunas (módulo 3).
Saídas: plano de estudos e registro de progresso.

IMPORTANTE: estes formatos foram escritos antes do kit oficial. Quando o kit chegar,
ajuste os campos para que os arquivos passem no validador do professor.
"""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Prioridade = Literal["alta", "media", "baixa"]
Nivel = Literal["nenhum", "basico", "intermediario", "avancado"]


# ---------------------------------------------------------------- entradas

class Experiencia(BaseModel):
    model_config = ConfigDict(extra="allow")

    titulo: str
    organizacao: str | None = None
    descricao: str | None = None


class Curriculo(BaseModel):
    model_config = ConfigDict(extra="allow")

    formando_id: str
    nome: str
    formacao: list[str] = Field(default_factory=list)
    habilidades: list[str] = Field(default_factory=list)
    experiencias: list[Experiencia] = Field(default_factory=list)
    projetos: list[str] = Field(default_factory=list)


class Lacuna(BaseModel):
    model_config = ConfigDict(extra="allow")

    habilidade: str
    prioridade: Prioridade
    justificativa: str | None = None


class DocumentoLacunas(BaseModel):
    model_config = ConfigDict(extra="allow")

    formando_id: str
    vaga_id: str | None = None
    cargo: str | None = None
    lacunas: list[Lacuna] = Field(min_length=1)


# ---------------------------------------------------------------- plano de estudos

class DiagnosticoHabilidade(BaseModel):
    habilidade: str = Field(description="Nome da habilidade, igual ao da lacuna")
    nivel_atual: Nivel = Field(description="Nível estimado só com base no currículo")
    nivel_alvo: Nivel
    justificativa: str = Field(description="Por que esse nível, citando o currículo ou a lacuna")


class EtapaEstudo(BaseModel):
    ordem: int = Field(ge=1)
    habilidade: str
    objetivos: list[str] = Field(min_length=1)
    topicos: list[str] = Field(min_length=1)
    semana_inicio: int = Field(ge=1)
    semana_fim: int = Field(ge=1)
    horas_estimadas: int = Field(ge=1)
    exercicios_previstos: int = Field(ge=0)


class PlanoEstudos(BaseModel):
    formando_id: str
    cargo_alvo: str | None = None
    data_inicio: str = Field(description="Data de início no formato AAAA-MM-DD")
    duracao_semanas: int = Field(ge=1)
    horas_por_semana: int = Field(ge=1)
    diagnostico: list[DiagnosticoHabilidade] = Field(min_length=1)
    etapas: list[EtapaEstudo] = Field(min_length=1)
    observacoes: str | None = None


# ---------------------------------------------------------------- registro de progresso

class Evidencia(BaseModel):
    tipo: Literal["exercicio_codigo", "exercicio_teorico", "projeto"]
    descricao: str
    nota: float = Field(ge=0, le=10)
    data: str


class HabilidadeAdquirida(BaseModel):
    habilidade: str
    nivel: Nivel
    evidencias: list[Evidencia] = Field(min_length=1)


class ResultadoExercicio(BaseModel):
    habilidade: str
    enunciado: str
    nota: float = Field(ge=0, le=10)
    aprovado: bool
    feedback: str
    data: str


class RegistroProgresso(BaseModel):
    formando_id: str
    atualizado_em: str
    exercicios: list[ResultadoExercicio] = Field(default_factory=list)
    habilidades_adquiridas: list[HabilidadeAdquirida] = Field(default_factory=list)
    ajustes_plano: list[str] = Field(default_factory=list)


CONTRATOS = {
    "curriculo": Curriculo,
    "lacunas": DocumentoLacunas,
    "plano": PlanoEstudos,
    "progresso": RegistroProgresso,
}

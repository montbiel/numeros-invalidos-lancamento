"""Modelos Pydantic para requisição e resposta da API."""
from datetime import date

from pydantic import BaseModel, field_validator, model_validator


class NumerosInvalidosQuery(BaseModel):
    """Parâmetros de consulta para o GET (query params)."""

    campanha: str
    data_inicio: date
    data_fim: date

    @field_validator("campanha")
    @classmethod
    def campanha_nao_vazia(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("O identificador da campanha (ID ou tag) não pode ser vazio")
        return v

    @field_validator("data_fim")
    @classmethod
    def data_fim_nao_pode_ser_futura(cls, v: date) -> date:
        hoje = date.today()
        if v > hoje:
            raise ValueError("A data final não pode ser superior à data de hoje")
        return v

    @model_validator(mode="after")
    def data_inicio_antes_ou_igual_fim(self):
        if self.data_inicio > self.data_fim:
            raise ValueError("A data de início não pode ser superior à data final")
        return self


class NumerosInvalidosResponse(BaseModel):
    """Resposta com a lista de números inválidos."""

    campanha_id: int
    data_inicio: date
    data_fim: date
    numeros_invalidos: list[str]
    total: int

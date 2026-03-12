"""API de números inválidos por campanha."""
from datetime import date

import psycopg2
from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse

from schemas import NumerosInvalidosQuery, NumerosInvalidosResponse
from repositories import buscar_numeros_invalidos

app = FastAPI(
    title="API Números Inválidos",
    description="Fornece a lista de números inválidos de uma campanha em um período.",
    version="1.0.0",
)


@app.get(
    "/numeros-invalidos",
    response_model=NumerosInvalidosResponse,
    summary="Listar números inválidos",
    description=(
        "Retorna os números inválidos da campanha no período informado. "
        "Informe o ID da campanha ou o nome da tag da campanha. "
        "A data final não pode ser superior à data de hoje."
    ),
)
def listar_numeros_invalidos(
    campanha: str = Query(
        ...,
        description="ID da campanha ou nome da tag da campanha (ex: trg-es-le13)",
    ),
    data_inicio: date = Query(..., description="Data inicial do período (YYYY-MM-DD)"),
    data_fim: date = Query(
        ...,
        description="Data final do período (YYYY-MM-DD), não pode ser maior que hoje",
    ),
):
    """GET com query params: campanha (ID ou tag), data_inicio, data_fim."""
    query = NumerosInvalidosQuery(
        campanha=campanha,
        data_inicio=data_inicio,
        data_fim=data_fim,
    )

    campanha_id, numeros = buscar_numeros_invalidos(
        campanha=query.campanha,
        data_inicio=query.data_inicio,
        data_fim=query.data_fim,
    )

    return NumerosInvalidosResponse(
        campanha_id=campanha_id,
        data_inicio=query.data_inicio,
        data_fim=query.data_fim,
        numeros_invalidos=numeros,
        total=len(numeros),
    )


@app.get("/health")
def health():
    """Verificação de saúde da API."""
    return {"status": "ok"}


@app.exception_handler(psycopg2.OperationalError)
def db_connection_error(request, exc):
    """Resposta quando não for possível conectar ao banco."""
    return JSONResponse(
        status_code=503,
        content={
            "detail": "Serviço temporariamente indisponível. Erro de conexão com o banco de dados.",
        },
    )

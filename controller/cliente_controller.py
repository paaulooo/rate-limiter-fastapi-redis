from fastapi import HTTPException, APIRouter, Depends
from sqlalchemy import exc
import uuid
from sqlalchemy.orm import Session
from util.sql_alchemy_conf import get_session
from schema.cliente_schema import ClienteCreate, ClienteResponse
import service.cliente_service as cliente_service

router = APIRouter(prefix="/clientes", tags=["clientes"])


@router.post("/", response_model=ClienteResponse)
def criar_cliente(cliente: ClienteCreate, session: Session = Depends(get_session)):
    try:
        return cliente_service.criar_cliente(session, cliente)
    except exc.IntegrityError:
        raise HTTPException(status_code=400, detail="Erro ao criar cliente")


@router.get("/", response_model=list[ClienteResponse])
def listar_clientes(session: Session = Depends(get_session)):
    return cliente_service.listar_clientes(session)


@router.get("/{id}", response_model=ClienteResponse)
def buscar_cliente_por_id(id: uuid.UUID, session: Session = Depends(get_session)):
    try:
        return cliente_service.buscar_cliente_por_id(session, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{id}", response_model=ClienteResponse)
def atualizar_cliente(id: uuid.UUID, cliente: ClienteCreate, session: Session = Depends(get_session)):
    try:
        return cliente_service.atualizar_cliente(session, id, cliente)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{id}", response_model=ClienteResponse)
def deletar_cliente(id: uuid.UUID, session: Session = Depends(get_session)):
    try:
        return cliente_service.deletar_cliente(session, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

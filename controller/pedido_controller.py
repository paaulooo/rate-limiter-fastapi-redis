import uuid
from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy import exc
from sqlalchemy.orm import Session
from util.sql_alchemy_conf import get_session
from schema.pedido_schema import PedidoCreate, PedidoResponse
import service.pedido_service as pedido_service

router = APIRouter(prefix="/pedidos", tags=["pedidos"])


@router.post("/", response_model=PedidoResponse)
def criar_pedido(pedido: PedidoCreate, session: Session = Depends(get_session)):
    try:
        return pedido_service.criar_pedido(session, pedido)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except exc.IntegrityError:
        raise HTTPException(status_code=400, detail="Cliente não encontrado")


@router.get("/", response_model=list[PedidoResponse])
def listar_pedidos(session: Session = Depends(get_session)):
    return pedido_service.listar_pedidos(session)


@router.get("/{id}", response_model=PedidoResponse)
def buscar_pedido_por_id(id: uuid.UUID, session: Session = Depends(get_session)):
    try:
        return pedido_service.buscar_pedido_por_id(session, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.patch("/{id}/status", response_model=PedidoResponse)
def atualizar_status(id: uuid.UUID, status: str = Body(..., embed=True), session: Session = Depends(get_session)):
    try:
        return pedido_service.atualizar_status(session, id, status)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{id}", response_model=PedidoResponse)
def deletar_pedido(id: uuid.UUID, session: Session = Depends(get_session)):
    try:
        return pedido_service.deletar_pedido(session, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from util.sql_alchemy_conf import get_session
from schema.produto_schema import ProdutoCreate, ProdutoResponse
import service.produto_service as produto_service

router = APIRouter(prefix="/produtos", tags=["produtos"])


@router.post("/", response_model=ProdutoResponse)
def criar_produto(produto: ProdutoCreate, session: Session = Depends(get_session)):
    return produto_service.criar_produto(session, produto)


@router.get("/", response_model=list[ProdutoResponse])
def listar_produtos(session: Session = Depends(get_session)):
    return produto_service.listar_produtos(session)


@router.get("/{id}", response_model=ProdutoResponse)
def buscar_produto_por_id(id: uuid.UUID, session: Session = Depends(get_session)):
    try:
        return produto_service.buscar_produto_por_id(session, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{id}", response_model=ProdutoResponse)
def atualizar_produto(id: uuid.UUID, produto: ProdutoCreate, session: Session = Depends(get_session)):
    try:
        return produto_service.atualizar_produto(session, id, produto)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{id}", response_model=ProdutoResponse)
def deletar_produto(id: uuid.UUID, session: Session = Depends(get_session)):
    try:
        return produto_service.deletar_produto(session, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

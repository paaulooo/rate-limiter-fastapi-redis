import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from model.produto import Produto
from schema.produto_schema import ProdutoCreate


def criar_produto(session: Session, dados: ProdutoCreate) -> Produto:
    produto = Produto(
        nome=dados.nome,
        quantidade_estoque=dados.quantidade_estoque,
        quantidade_pedido=dados.quantidade_pedido,
        prc_unit=dados.prc_unit,
    )
    session.add(produto)
    session.commit()
    session.refresh(produto)
    return produto


def listar_produtos(session: Session) -> list[Produto]:
    return session.scalars(select(Produto)).all()


def buscar_produto_por_id(session: Session, id: uuid.UUID) -> Produto:
    produto = session.get(Produto, id)
    if not produto:
        raise ValueError("Produto não encontrado")
    return produto
    

def atualizar_produto(session: Session, id: uuid.UUID, dados: ProdutoCreate) -> Produto:
    produto = session.get(Produto, id)
    if not produto:
        raise ValueError("Produto não encontrado")
    produto.nome = dados.nome
    produto.quantidade_estoque = dados.quantidade_estoque
    produto.quantidade_pedido = dados.quantidade_pedido
    produto.prc_unit = dados.prc_unit
    session.commit()
    session.refresh(produto)
    return produto


def deletar_produto(session: Session, id: uuid.UUID) -> Produto:
    produto = session.get(Produto, id)
    if not produto:
        raise ValueError("Produto não encontrado")
    session.delete(produto)
    session.commit()
    return produto

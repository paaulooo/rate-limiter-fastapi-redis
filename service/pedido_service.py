import uuid
from decimal import Decimal
from sqlalchemy.orm import Session
from sqlalchemy import select
from model.pedido import Pedido, PedidoProduto
from model.produto import Produto
from schema.pedido_schema import PedidoCreate


def criar_pedido(session: Session, dados: PedidoCreate) -> Pedido:
    produto_ids = [item.produto_id for item in dados.itens]

    if len(produto_ids) != len(set(produto_ids)):
        raise ValueError("Produto duplicado no pedido")

    produtos_map = {
        p.id: p
        for p in session.scalars(select(Produto).where(Produto.id.in_(produto_ids))).all()
    }

    if len(produtos_map) != len(produto_ids):
        raise ValueError("Algum produto não foi encontrado")

    itens = [
        PedidoProduto(produto_id=item.produto_id, quantidade=item.quantidade)
        for item in dados.itens
    ]

    valor_total = Decimal(sum(
        produtos_map[item.produto_id].prc_unit * item.quantidade
        for item in dados.itens
    ))

    pedido = Pedido(
        cliente_id=dados.cliente_id,
        status=dados.status,
        valor_total=valor_total,
        itens=itens,
    )
    session.add(pedido)
    session.commit()
    session.refresh(pedido)
    return pedido


def listar_pedidos(session: Session) -> list[Pedido]:
    return session.scalars(select(Pedido)).all()


def buscar_pedido_por_id(session: Session, id: uuid.UUID) -> Pedido:
    pedido = session.get(Pedido, id)
    if not pedido:
        raise ValueError("Pedido não encontrado")
    return pedido


def atualizar_status(session: Session, id: uuid.UUID, status: str) -> Pedido:
    pedido = session.get(Pedido, id)
    if not pedido:
        raise ValueError("Pedido não encontrado")
    pedido.status = status
    session.commit()
    session.refresh(pedido)
    return pedido


def deletar_pedido(session: Session, id: uuid.UUID) -> Pedido:
    pedido = session.get(Pedido, id)
    if not pedido:
        raise ValueError("Pedido não encontrado")
    session.delete(pedido)
    session.commit()
    return pedido

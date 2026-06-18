import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from model.cliente import Cliente
from schema.cliente_schema import ClienteCreate


def criar_cliente(session: Session, dados: ClienteCreate) -> Cliente:
    cliente = Cliente(nome=dados.nome, email=dados.email, cpf=dados.cpf)
    session.add(cliente)
    session.commit()
    session.refresh(cliente)
    return cliente


def listar_clientes(session: Session) -> list[Cliente]:
    return session.scalars(select(Cliente)).all()


def buscar_cliente_por_id(session: Session, id: uuid.UUID) -> Cliente:
    cliente = session.get(Cliente, id)
    if not cliente:
        raise ValueError("Cliente não encontrado")
    return cliente


def atualizar_cliente(session: Session, id: uuid.UUID, dados: ClienteCreate) -> Cliente:
    cliente = session.get(Cliente, id)
    if not cliente:
        raise ValueError("Cliente não encontrado")
    cliente.nome = dados.nome
    cliente.email = dados.email
    cliente.cpf = dados.cpf
    session.commit()
    session.refresh(cliente)
    return cliente


def deletar_cliente(session: Session, id: uuid.UUID) -> Cliente:
    cliente = session.get(Cliente, id)
    if not cliente:
        raise ValueError("Cliente não encontrado")
    session.delete(cliente)
    session.commit()
    return cliente

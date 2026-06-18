from sqlalchemy.orm import relationship, Mapped, mapped_column
from model.base import Base
from sqlalchemy import String
from typing import List, TYPE_CHECKING
import uuid

if TYPE_CHECKING:
    from model.pedido import Pedido


class Cliente(Base):
    __tablename__ = "clientes"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    nome: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(String(255))
    cpf: Mapped[str] = mapped_column(String(11))

    pedidos: Mapped[List["Pedido"]] = relationship("Pedido", back_populates="cliente")

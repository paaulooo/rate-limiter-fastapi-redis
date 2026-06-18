from sqlalchemy.orm import relationship, Mapped, mapped_column
from model.produto import Produto
from model.base import Base
from decimal import Decimal
from datetime import datetime
from sqlalchemy import Numeric, String, ForeignKey, Integer, DateTime
from typing import TYPE_CHECKING
import uuid

if TYPE_CHECKING:
    from model.cliente import Cliente


class PedidoProduto(Base):
    __tablename__ = "pedido_produto"

    pedido_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("pedidos.id"), primary_key=True)
    produto_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("produtos.id"), primary_key=True)
    quantidade: Mapped[int] = mapped_column(Integer, nullable=False)

    produto: Mapped["Produto"] = relationship("Produto")


class Pedido(Base):
    __tablename__ = "pedidos"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    cliente_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("clientes.id"))
    valor_total: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=0)
    data_pedido: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    status: Mapped[str] = mapped_column(String(50))

    cliente: Mapped["Cliente"] = relationship("Cliente", back_populates="pedidos")
    itens: Mapped[list["PedidoProduto"]] = relationship("PedidoProduto", cascade="all, delete-orphan")

from model.base import Base
from decimal import Decimal
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Numeric, String
import uuid


class Produto(Base):
    __tablename__ = "produtos"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    nome: Mapped[str] = mapped_column(String(255))
    quantidade_pedido: Mapped[int]
    quantidade_estoque: Mapped[int]
    prc_unit: Mapped[Decimal] = mapped_column(Numeric(10, 2))

import uuid
from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel, Field
from schema.produto_schema import ProdutoResponse


class PedidoItemCreate(BaseModel):
    produto_id: uuid.UUID
    quantidade: int = Field(gt=0)


class PedidoCreate(BaseModel):
    cliente_id: uuid.UUID
    itens: list[PedidoItemCreate]
    status: str


class PedidoItemResponse(BaseModel):
    produto: ProdutoResponse
    quantidade: int

    model_config = {"from_attributes": True}


class PedidoResponse(BaseModel):
    id: uuid.UUID
    cliente_id: uuid.UUID
    valor_total: Decimal
    data_pedido: datetime
    status: str
    itens: list[PedidoItemResponse]

    model_config = {"from_attributes": True}

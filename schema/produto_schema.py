import uuid
from decimal import Decimal
from pydantic import BaseModel, field_validator


class ProdutoCreate(BaseModel):
    nome: str
    quantidade_estoque: int
    quantidade_pedido: int
    prc_unit: Decimal

    @field_validator('prc_unit')
    @classmethod
    def verifica_preco(cls, v: Decimal) -> Decimal:
        if v <= 0:
            raise ValueError("O preço deve ser maior que zero!")
        return v

    @field_validator('quantidade_pedido', 'quantidade_estoque')
    @classmethod
    def verifica_quantidade(cls, v: int) -> int:
        if v < 0:
            raise ValueError("A quantidade deve ser maior ou igual a zero!")
        return v


class ProdutoResponse(BaseModel):
    id: uuid.UUID
    nome: str
    quantidade_estoque: int
    quantidade_pedido: int
    prc_unit: Decimal

    model_config = {"from_attributes": True}

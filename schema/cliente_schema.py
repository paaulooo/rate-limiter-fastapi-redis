from pydantic import EmailStr
import uuid
from pydantic import BaseModel, field_validator


class ClienteCreate(BaseModel):
    nome: str
    email: EmailStr
    cpf: str

    @field_validator('nome')
    @classmethod
    def verifica_nome(cls, v: str) -> str:
        if len(v) < 3:
            raise ValueError("O nome deve ter pelo menos 3 caracteres!")
        return v

    @field_validator('cpf')
    @classmethod
    def verifica_cpf(cls, v: str) -> str:
        if len(v) != 11:
            raise ValueError("O CPF deve ter 11 caracteres!")
        if not v.isdigit():
            raise ValueError("O CPF deve conter apenas números!")
        return v
    
class ClienteResponse(BaseModel):
    id: uuid.UUID
    nome: str
    email: str
    cpf: str

    model_config = {"from_attributes": True}

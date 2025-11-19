from typing import Optional
from sqlmodel import Field, SQLModel


# -----------------------------
#        TABLA CLIENTE
# -----------------------------
from typing import Optional
from sqlmodel import SQLModel, Field

class ClienteBase(SQLModel):
    nombres: str = Field(index=True)
    apellidos: str
    correo: str = Field(index=True)


class Cliente(ClienteBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


# ------ Modelos API -------
class ClienteCreate(ClienteBase):
    pass


class ClienteRead(ClienteBase):
    id: int


class ClienteUpdate(SQLModel):
    nombres: Optional[str] = None
    apellidos: Optional[str] = None
    correo: Optional[str] = None



# -----------------------------
#        TABLA PRODUCTO
# -----------------------------
class ProductoBase(SQLModel):
    nombre: str = Field(index=True)
    cantidad: int
    categoria_id: Optional[int] = Field(default=None, foreign_key="categoria.id")


class Producto(ProductoBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


# ----------- Modelos API -----------
class ProductoCreate(ProductoBase):
    pass


class ProductoRead(ProductoBase):
    id: int


class ProductoUpdate(SQLModel):
    nombre: Optional[str] = None
    cantidad: Optional[int] = None
    categoria_id: Optional[int] = None


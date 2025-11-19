from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select
from database import get_session
from schemas import Cliente, ClienteCreate, ClienteRead, ClienteUpdate

router = APIRouter(prefix="/clientes", tags=["Clientes"])


# -----------------------------
#           CREATE
# -----------------------------
@router.post("/", response_model=ClienteRead)
def crear_cliente(data: ClienteCreate, session: Session = Depends(get_session)):
    cliente = Cliente.from_orm(data)
    session.add(cliente)
    session.commit()
    session.refresh(cliente)
    return cliente


# -----------------------------
#            READ
# -----------------------------
@router.get("/", response_model=list[ClienteRead])
def listar_clientes(session: Session = Depends(get_session)):
    clientes = session.exec(select(Cliente)).all()
    return clientes


@router.get("/{cliente_id}", response_model=ClienteRead)
def obtener_cliente(cliente_id: int, session: Session = Depends(get_session)):
    cliente = session.get(Cliente, cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente


# -----------------------------
#           UPDATE
# -----------------------------
@router.put("/{cliente_id}", response_model=ClienteRead)
def actualizar_cliente(
    cliente_id: int,
    data: ClienteUpdate,
    session: Session = Depends(get_session)
):
    cliente = session.get(Cliente, cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")

    # Actualizar solo valores enviados
    data_dict = data.dict(exclude_unset=True)
    for key, value in data_dict.items():
        setattr(cliente, key, value)

    session.add(cliente)
    session.commit()
    session.refresh(cliente)
    return cliente


# -----------------------------
#           DELETE
# -----------------------------
@router.delete("/{cliente_id}")
def eliminar_cliente(cliente_id: int, session: Session = Depends(get_session)):
    cliente = session.get(Cliente, cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")

    session.delete(cliente)
    session.commit()
    return {"message": "Cliente eliminado correctamente"}

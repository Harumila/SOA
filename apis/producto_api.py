from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from database import get_session
from services.producto_service import ProductoService
from schemas import ProductoRead, ProductoCreate, ProductoUpdate

# Crea un router para los endpoints de productos
router = APIRouter(
    prefix="/productos",
    tags=["productos"],
)

def get_producto_service(session: Session = Depends(get_session)) -> ProductoService:
    """
    Función de dependencia para obtener una instancia del servicio de productos.
    """
    return ProductoService(session)

@router.post("/", response_model=ProductoRead, status_code=status.HTTP_201_CREATED)
def create_producto(
    *,
    producto_create: ProductoCreate,
    service: ProductoService = Depends(get_producto_service)
):
    """
    Crea un nuevo producto.
    """
    return service.create(producto_create)

@router.get("/", response_model=list[ProductoRead])
def read_productos(
    *,
    skip: int = 0,
    limit: int = 100,
    service: ProductoService = Depends(get_producto_service)
):
    """
    Obtiene una lista de productos.
    """
    return service.get_all(skip=skip, limit=limit)

@router.get("/{producto_id}", response_model=ProductoRead)
def read_producto(
    *,
    producto_id: int,
    service: ProductoService = Depends(get_producto_service)
):
    """
    Obtiene un producto por su ID.
    """
    db_producto = service.get_by_id(producto_id)
    if not db_producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_producto

@router.patch("/{producto_id}", response_model=ProductoRead)
def update_producto(
    *,
    producto_id: int,
    producto_update: ProductoUpdate,
    service: ProductoService = Depends(get_producto_service)
):
    """
    Actualiza un producto existente.
    """
    db_producto = service.update(producto_id, producto_update)
    if not db_producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_producto

@router.delete("/{producto_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_producto(
    *,
    producto_id: int,
    service: ProductoService = Depends(get_producto_service)
):
    """
    Elimina un producto.
    """
    deleted_producto = service.delete(producto_id)
    if not deleted_producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    # No se retorna contenido en una respuesta 204
    return

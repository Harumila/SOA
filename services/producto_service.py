from sqlmodel import Session
from repositories.producto_repository import ProductoRepository
from schemas import ProductoCreate, ProductoUpdate, Producto

class ProductoService:
    """
    Capa de servicio para la lógica de negocio de Productos.
    """

    def __init__(self, session: Session):
        self.repository = ProductoRepository(session)

    def get_all(self, skip: int = 0, limit: int = 100) -> list[Producto]:
        """
        Obtiene todos los productos.
        """
        return self.repository.get_all_productos(skip, limit)

    def get_by_id(self, producto_id: int) -> Producto | None:
        """
        Obtiene un producto por su ID.
        """
        return self.repository.get_producto_by_id(producto_id)

    def create(self, producto_create: ProductoCreate) -> Producto:
        """
        Crea un nuevo producto.
        Aquí se podría agregar lógica de negocio, como validaciones adicionales.
        """
        return self.repository.create_producto(producto_create)

    def update(self, producto_id: int, producto_update: ProductoUpdate) -> Producto | None:
        """
        Actualiza un producto.
        """
        return self.repository.update_producto(producto_id, producto_update)

    def delete(self, producto_id: int) -> Producto | None:
        """
        Elimina un producto.
        """
        return self.repository.delete_producto(producto_id)

from sqlmodel import Session, select
from schemas import Producto, ProductoCreate, ProductoUpdate

class ProductoRepository:
    """
    Capa de acceso a datos para la entidad Producto.
    """

    def __init__(self, session: Session):
        self.session = session

    def get_all_productos(self, skip: int = 0, limit: int = 100) -> list[Producto]:
        """
        Obtiene todos los productos de la base de datos con paginación.
        """
        statement = select(Producto).offset(skip).limit(limit)
        return self.session.exec(statement).all()

    def get_producto_by_id(self, producto_id: int) -> Producto | None:
        """
        Obtiene un producto por su ID.
        """
        return self.session.get(Producto, producto_id)

    def create_producto(self, producto_create: ProductoCreate) -> Producto:
        """
        Crea un nuevo producto en la base de datos.
        """
        # Crea una instancia del modelo de tabla a partir del modelo de creación
        db_producto = Producto.model_validate(producto_create)
        
        self.session.add(db_producto)
        self.session.commit()
        self.session.refresh(db_producto)
        return db_producto

    def update_producto(self, producto_id: int, producto_update: ProductoUpdate) -> Producto | None:
        """
        Actualiza un producto existente en la base de datos.
        """
        db_producto = self.get_producto_by_id(producto_id)
        if db_producto:
            # Obtiene los datos del modelo de actualización que no son None
            update_data = producto_update.model_dump(exclude_unset=True)
            # Actualiza los campos del objeto de base de datos
            for key, value in update_data.items():
                setattr(db_producto, key, value)
            
            self.session.add(db_producto)
            self.session.commit()
            self.session.refresh(db_producto)
        return db_producto

    def delete_producto(self, producto_id: int) -> Producto | None:
        """
        Elimina un producto de la base de datos.
        """
        db_producto = self.get_producto_by_id(producto_id)
        if db_producto:
            self.session.delete(db_producto)
            self.session.commit()
            # Nota: El objeto db_producto ya no es válido aquí y no debe ser usado.
            # Se retorna para que el servicio/api pueda confirmar qué se eliminó.
        return db_producto

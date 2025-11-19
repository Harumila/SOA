from sqlmodel import create_engine, Session

# RECUERDA: Nunca expongas tus credenciales directamente en el código.
# Utiliza variables de entorno o un sistema de gestión de secretos.
#
# Formato de la cadena de conexión para MySQL con mysql-connector-python:
# "mysql+mysqlconnector://<user>:<password>@<host>[:<port>]/<dbname>"
#
# Reemplaza los valores de abajo con tus credenciales de MySQL.
MYSQL_USER = "root"
MYSQL_PASSWORD = ""
MYSQL_HOST = "localhost"
MYSQL_DB = "SOA"
MYSQL_PORT = "3306" # Puerto por defecto de MySQL

# Construye la URL de la base de datos
DATABASE_URL = f"mysql+mysqlconnector://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}"

# Crea el motor de la base de datos
engine = create_engine(DATABASE_URL, echo=True)

def get_session():
    """
    Proporciona una sesión de base de datos a través de la inyección de dependencias de FastAPI.
    """
    with Session(engine) as session:
        yield session

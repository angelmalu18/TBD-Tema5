
import os
from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Cargar las variables del archivo .env
load_dotenv()

# Obtener la dirección de conexión a PostgreSQL
DATABASE_URL = os.getenv("DATABASE_URL")

# Crear la conexión con PostgreSQL
engine = create_engine(DATABASE_URL)

# Crear las sesiones para trabajar con la base de datos
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base para crear nuestros modelos ORM
Base = declarative_base()


# Función para obtener una sesión de base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

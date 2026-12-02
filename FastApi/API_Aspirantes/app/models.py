
from sqlalchemy import Column, Integer, String
from app.database import Base


class Aspirante(Base):
    __tablename__ = "aspirantes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    apellidos = Column(String(100), nullable=False)
    correo = Column(String(150), unique=True, nullable=False)
    telefono = Column(String(20), nullable=False)
    carrera = Column(String(100), nullable=False)

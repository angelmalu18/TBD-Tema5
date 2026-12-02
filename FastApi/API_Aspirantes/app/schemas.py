
from pydantic import BaseModel, ConfigDict, EmailStr


# Datos que recibiremos al registrar un aspirante
class AspiranteCreate(BaseModel):
    nombre: str
    apellidos: str
    correo: EmailStr
    telefono: str
    carrera: str


# Datos que devolveremos al consultar un aspirante
class AspiranteResponse(BaseModel):
    id: int
    nombre: str
    apellidos: str
    correo: EmailStr
    telefono: str
    carrera: str

    model_config = ConfigDict(from_attributes=True)

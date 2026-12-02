
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app import models, schemas
from fastapi.middleware.cors import CORSMiddleware

# Crear las tablas en PostgreSQL
Base.metadata.create_all(bind=engine)


# Crear la aplicación
app = FastAPI(
    title="API de Aspirantes",
    description="API REST con Python, FastAPI, PostgreSQL y ORM",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200", "http://127.0.0.1:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ruta principal
@app.get("/")
def inicio():
    return {
        "mensaje": "API de Aspirantes funcionando correctamente"
    }


# REGISTRAR ASPIRANTE
@app.post("/aspirantes/")
def crear_aspirante(
    aspirante: schemas.AspiranteCreate,
    db: Session = Depends(get_db)
):
    existente = db.query(models.Aspirante).filter(
        models.Aspirante.correo == aspirante.correo
    ).first()

    if existente:
        raise HTTPException(
            status_code=400,
            detail="El correo ya está registrado"
        )

    nuevo = models.Aspirante(**aspirante.model_dump())

    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)

    return schemas.AspiranteResponse.model_validate(nuevo)


# CONSULTAR TODOS LOS ASPIRANTES
@app.get("/aspirantes/")
def consultar_aspirantes(db: Session = Depends(get_db)):
    aspirantes = db.query(models.Aspirante).all()

    return [
        schemas.AspiranteResponse.model_validate(a)
        for a in aspirantes
    ]


# CONSULTAR UN ASPIRANTE POR ID
@app.get("/aspirantes/{id}")
def consultar_aspirante(id: int, db: Session = Depends(get_db)):
    aspirante = db.query(models.Aspirante).filter(
        models.Aspirante.id == id
    ).first()

    if aspirante is None:
        raise HTTPException(
            status_code=404,
            detail="Aspirante no encontrado"
        )

    return schemas.AspiranteResponse.model_validate(aspirante)


# ACTUALIZAR ASPIRANTE
@app.put("/aspirantes/{id}")
def actualizar_aspirante(
    id: int,
    datos: schemas.AspiranteCreate,
    db: Session = Depends(get_db)
):
    aspirante = db.query(models.Aspirante).filter(
        models.Aspirante.id == id
    ).first()

    if aspirante is None:
        raise HTTPException(
            status_code=404,
            detail="Aspirante no encontrado"
        )

    existente = db.query(models.Aspirante).filter(
        models.Aspirante.correo == datos.correo,
        models.Aspirante.id != id
    ).first()

    if existente:
        raise HTTPException(
            status_code=400,
            detail="El correo ya pertenece a otro aspirante"
        )

    for campo, valor in datos.model_dump().items():
        setattr(aspirante, campo, valor)

    db.commit()
    db.refresh(aspirante)

    return schemas.AspiranteResponse.model_validate(aspirante)


# ELIMINAR ASPIRANTE
@app.delete("/aspirantes/{id}")
def eliminar_aspirante(id: int, db: Session = Depends(get_db)):
    aspirante = db.query(models.Aspirante).filter(
        models.Aspirante.id == id
    ).first()

    if aspirante is None:
        raise HTTPException(
            status_code=404,
            detail="Aspirante no encontrado"
        )

    db.delete(aspirante)
    db.commit()

    return {
        "mensaje": "Aspirante eliminado correctamente",
        "id": id
    }

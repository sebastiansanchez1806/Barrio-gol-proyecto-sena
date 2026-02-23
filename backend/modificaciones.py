from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from conexion import get_db
from sqlalchemy.exc import SQLAlchemyError

app = FastAPI()
@app.post("/agregar-fecha-video")
async def agregar_fecha_video(db: Session = Depends(get_db)):
    try:
        sql = text("ALTER TABLE uservideos ADD COLUMN fecha_subida TIMESTAMP DEFAULT CURRENT_TIMESTAMP")
        db.execute(sql)
        db.commit()
        return {"mensaje": "Columna 'fecha_subida' agregada correctamente"}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
    

@app.post("/crear-tabla-codigos-recuperacion")
async def crear_tabla_codigos_recuperacion(db: Session = Depends(get_db)):
    try:
        sql = text("""
            CREATE TABLE IF NOT EXISTS codigos_recuperacion (
                correo VARCHAR(50) PRIMARY KEY,
                codigo VARCHAR(6) NOT NULL,
                expiracion TIMESTAMP NOT NULL
            );
        """)
        db.execute(sql)
        db.commit()
        return {"mensaje": "Tabla 'codigos_recuperacion' creada correctamente"}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Error al crear la tabla: {str(e)}")
    

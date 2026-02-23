from pydantic import BaseModel, Field
from fastapi import File, Form, UploadFile
<<<<<<< HEAD
from typing import Optional
from datetime import date, datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String

from conexion import Base
=======
from typing import Optional,List
from datetime import datetime
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e

class RegistroBase(BaseModel):
    documento: str = Form(...)
    nombre: str = Form(...)
    ciudad :str = Form(...)
    descripcion:str = Form(...)
    celular: str = Form(...)
    correo: str = Form(...)
    contraseña: str = Form(...)
    fecha_nacimiento: str = Form(...)
    Edad : int = Form(...)
    posicion : str = Form(...)
    imagen : Optional[str]=None
    equipos_tiene: Optional [int]  = 0

class PQRSBase(BaseModel):
    tipo: str
    comentario: str
    fecha_radicacion: date

class PQRSCreate(PQRSBase):
    documento_usuario: str

class PQRSResponse(PQRSBase):
    id: str
    documento_usuario: str
    respuesta: str = "No hay respuesta aún"

    class Config:
        orm_mode = True


class LoginRequest(BaseModel):
    correo: str
    contraseña: str

class ConfirmarContraseñaRequest(BaseModel):
    documento: str
    contraseña_actual: str

class ActualizarContraseñaNuevaRequest(BaseModel):
    documento: str
    contraseña_nueva: str
class ContactForm(BaseModel):
    nombre: str
    queja_reclamo_quest: str
    email: str 
    celular: str
    comentario: str
    fecha_radicacion : str
    ciudad : str
    
class Contactousuers(BaseModel):
    nombre : str
    email : str 
    celular : str


class JugadorForm(BaseModel):
    nombre : str
    posicion : str
    email : str 
    celular : str 
    equipo : str
    Edad : str

class DatosTeams(BaseModel):
    Id_team: int 
    nombreteam: str
    puntos: int = Field(..., description="Puntos acumulados del equipo")
    nivel: int = Field(..., description="Nivel del equipo")
    Descripcion: str
    numeropeople: int = Field(..., description="Número de miembros del equipo")
    capitanteam: str
    requisitos_join: str
    location: str
    logoTeam: Optional[str] = None

    class Config:
        from_attributes = True
class EquipoInfo(BaseModel):
    id: Optional[int]
    nombre: Optional[str]
    logo: Optional[str]

class CreadorInfo(BaseModel):
    documento: Optional[str]
    nombre: Optional[str]
    logo: Optional[str]

class PartidoResultadoInfo(BaseModel):
    equipo_local: EquipoInfo
    equipo_visitante: EquipoInfo
    goles_local: int
    goles_visitantes: int
    resultado: str

class PartidoFinalizadoResponse(BaseModel):
    id_partido: int
    nombre_partido: str
    dia: str
    resultado_partido: PartidoResultadoInfo
    creador: CreadorInfo
    logomatch: Optional[str] = None


class SolicitudIngresoOut(BaseModel):
    id: int
    documento_usuario: str
    id_equipo: int
    estado: str
    fecha_solicitud: str

    class Config:
        from_attributes = True
class SolicitudUnion(BaseModel):
    documento_usuario: str
    
class PublicacionGaleria(BaseModel):
    id_team: int
    descripcion: str
    tipo_media: str
    archivo_url: Optional[str] = None

class NotificacionEquipoBase(BaseModel):
    id_equipo: int
    documento_usuario: str
    descripcion: str

class NotificacionEquipoRespuesta(NotificacionEquipoBase):
    fecha: datetime

    class Config:
        from_attributes = True

class UsuarioNotificacion(BaseModel):
    nombre: Optional[str]
    documento: str
class videos(BaseModel):
    id: int
    url: str
    descripcion: str
    likes: int = 0  
<<<<<<< HEAD
    fecha_subida: datetime 

class ReporteCreate(BaseModel):
    motivo: str
    descripcion: str
    usuario_documento: str 
=======
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e

class LikeCreate(BaseModel):
    video_id: int
class LikeResponse(BaseModel):
    id: int
    video_id: int
    usuario_id: str  
    timestamp: datetime
    class Config:
        from_attributes = True
class LikeCountResponse(BaseModel):
    video_id: int
    total_likes: int
<<<<<<< HEAD
from pydantic import BaseModel
from typing import Optional, List
=======

     
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e

class Torneo(BaseModel):
    id_torneo: int
    nombre: str
    documento_creador: str
<<<<<<< HEAD
    tp_futbol: str 
    tipo_torneo: str  
    fecha_inicio: str
    ubicacion: str
    como_llegar: str 
=======
    tp_futbol: str  
    tipo_torneo: str  # Eliminación directa, liga, grupos, etc.
    fecha_inicio: str
    ubicacion: str
    como_llegar: str  
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e
    lugar: str
    
    imagen_cancha: Optional[UploadFile] = File(None)
    torneo_logo: Optional[UploadFile] = File(None)
    numero_participantes: int
    premiacion: str
    reglas: str

<<<<<<< HEAD
    categorias: str 
=======
    categorias: str  
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e
    costo_inscripcion: float

    torneo_logo: Optional[str] = None  
    estado: Optional[str] = "en espera"
    id_ganador: Optional[int] = None

class TorneoFinalizar(BaseModel):
    id_ganador: int

class SolicitudTorneo(BaseModel):
    id_solicitud: int
    id_torneo: int
    documento_equipo: str
    estado: Optional[str] = "pendiente" 

<<<<<<< HEAD
class EquipoResponse(BaseModel):
    id: int
    nombre: str
    logo: str
=======
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e

    class Config:
        orm_mode = True

class ParticipanteResponse(BaseModel):
    id: int
    nombre: str
    logo: str
    estado: str

    class Config:
        orm_mode = True

class ResultadoTorneoResponse(BaseModel):
    ganador: EquipoResponse
    perdedores: List[EquipoResponse]
class CreadorResponse(BaseModel):
    documento: str
    nombre: str
    imagen: Optional[str]

    class Config:
        orm_mode = True

class TorneoResponse(BaseModel):
    id: int
    nombre: str
    tipo: str
    ubicacion: str
    fecha_inicio: str
    estado: str
    logo: Optional[str]
    premiacion: str
    categorias: str
    costo_inscripcion: float
    reglas: str
    creador: CreadorResponse

    class Config:
        orm_mode = True

class ResultadoTorneoCompletoResponse(BaseModel):
    torneo: TorneoResponse
    ganador: EquipoResponse
    perdedores: List[EquipoResponse]

    class Config:
        orm_mode = True

class EquipoConResultado(BaseModel):
    id: int
    nombre: str
    logo: str
    resultado: int

class EnfrentamientoResultado(BaseModel):
    id_enfrentamiento: int
    fecha: str
    hora: str
    estado: str
    equipo_a: EquipoConResultado
    equipo_b: EquipoConResultado

class EnfrentamientosTorneoResponse(BaseModel):
    id_torneo: int
    enfrentamientos: List[EnfrentamientoResultado]

class ResultadoEnfrentamiento(BaseModel):
    id_equipo_1: int
    goles_equipo_1: int
    id_equipo_2: int
    goles_equipo_2: int
class EnfrentamientoBase(BaseModel):
    id_torneo: int
    fecha: str
    hora: str
    equipo_a: int       
    equipo_b: int 
    resultado_a: Optional[int] = None
    resultado_b: Optional[int] = None
    ganador: Optional[str] = None
    
class StatusTorneoResponse(BaseModel):
    estado: str  
    nombre_equipo: Optional[str] = None
    id_equipo: Optional[int] = None
    es_creador: bool

class EnfrentamientoCreate(EnfrentamientoBase):
    pass

    class Config:
        orm_mode = True

class Enfrentamiento(EnfrentamientoBase):
    id_enfrentamiento: int

    class Config:
        orm_mode = True
class Partidos(BaseModel):
    id_Partido: int
    name: str
    hora: str
    dia: str
    apuesta: float
    ubicacionpartido: str
    logomatch: Optional[str] = None
    imagen_cancha: Optional[str] = None
    tipo_futbol: str
    equipo_local: str
    equipo_visitante: Optional[str] = None
    estado_partido: Optional[str] = "buscando_competidor"
    ganador: Optional[str] = None
    Documento_Creador_P: str
<<<<<<< HEAD
    creador: CreadorResponse
=======

>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e
    reglas: Optional[str] = None
    como_llegar: Optional[str] = None
    goles_local: int = 0  
    goles_visitantes: int = 0 
<<<<<<< HEAD
    lugar: Optional[str] = None 
=======

>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e
    class Config:
        from_attributes = True  
class SolicitudUnirseBase(BaseModel):
    id_usuario: int
    id_equipo: int
    id_partido: int
class SolicitudUnirseCreate(SolicitudUnirseBase):
    id_partido: int

class SolicitudUnirse(SolicitudUnirseBase):
    id_solicitud: int
    estado: str

    class Config:
        from_attributes = True
class GolesUpdate(BaseModel):
    goles_local: int
    goles_visitante: int

class Message(BaseModel):
    team_id: int
    sender: str
    content: str
class ReporteUsuarioSchema(BaseModel):
    documento_reportado: str
    documento_reportante: str
    motivo: str
    comentario: Optional[str] = None 
    fecha_reporte: datetime
class CorreoRequest(BaseModel):
    correo: str

class RecuperarContraseñaRequest(BaseModel):
    correo: str
    codigo: str
    contraseña_nueva: str

class VerificarCodigoRequest(BaseModel):
    correo: str
    codigo: str


class CodigoActualizacionCorreo(Base):
    __tablename__ = "codigos_actualizacion_correo"
    documento = Column(String(50), ForeignKey('usuarios.documento'), primary_key=True, index=True)
    nuevo_correo = Column(String(50), nullable=False)
    codigo = Column(String(6), nullable=False)
    expiracion = Column(DateTime, nullable=False)
class CorreoActualizarRequest(BaseModel):
    documento: str
    nuevo_correo: str
class ConfirmarCorreoRequest(BaseModel):
    documento: str
    nuevo_correo: str
    codigo: str

class CorreoRegistroRequest(BaseModel):
    correo: str
    
class CodigoVerificacionRequest(BaseModel):
    correo: str
    codigo: str



class ReportePartido(BaseModel):
    documento_reporta: str
    id_equipo_reporta: int
    motivo: str = Field(..., min_length=20, max_length=500)
    id_partido_reportado: int
    class Config:
        orm_mode = True

class PartidosPaginadosResponse(BaseModel):
    partidos: List[PartidoFinalizadoResponse]
    tiene_mas: bool
<<<<<<< HEAD
# Unifica todas las importaciones en un solo bloque
import os

import smtplib
from dotenv import load_dotenv
from datetime import datetime, timedelta
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import uuid
from fastapi import FastAPI, UploadFile, File, Form, Depends, HTTPException, Query, WebSocket, WebSocketDisconnect, status
from jinja2 import Environment, FileSystemLoader
from sqlalchemy.orm import Session
=======
from datetime import datetime
from fastapi import FastAPI,UploadFile,File ,Form , Depends, HTTPException, Query,WebSocket
from sqlalchemy.orm import Session,joinedload
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e
import bcrypt
from sqlalchemy import and_, desc, or_
from modelo import CodigoRecuperacion, CodigoRegistro, Enfrentamientos, NotificacionesEquipo, Registro, SolicitudesIngreso, VideoReport
import uvicorn
from pydantic import BaseModel
from fastapi_socketio import SocketManager
from conexion import engine, get_db
<<<<<<< HEAD
from modelo import Base, Contacto, Jugador, Contacto_usuarios, Equipos, ReporteUsuario, SolicitudesTorneo, UserVideos, Torneos, partidos, Equipos, Registro, Messages as Mensajes
import modelo
from schemas import CodigoActualizacionCorreo, CodigoVerificacionRequest, ConfirmarCorreoRequest, CorreoActualizarRequest, CorreoRegistroRequest, CorreoRequest, CreadorResponse, EnfrentamientoResultado, EnfrentamientosTorneoResponse, EquipoConResultado, EquipoResponse, NotificacionEquipoBase, NotificacionEquipoRespuesta, ParticipanteResponse, PartidoFinalizadoResponse, PartidosPaginadosResponse, RegistroBase as clie, LoginRequest, ReporteCreate, ReporteUsuarioSchema, ResultadoEnfrentamiento, ResultadoTorneoCompletoResponse, SolicitudUnion, SolicitudUnirseCreate, StatusTorneoResponse, TorneoResponse, VerificarCodigoRequest, ActualizarContraseñaNuevaRequest, ConfirmarContraseñaRequest, RecuperarContraseñaRequest
from schemas import ContactForm, Contactousuers, JugadorForm, DatosTeams, Message, Torneo, Partidos, DatosTeams
from modelo import GaleriaEquipo, Like, SolicitudUnirse
from typing import Any, Dict, List, Optional
from fastapi.middleware.cors import CORSMiddleware
import random
import socketio
import requests
from passlib.context import CryptContext
=======
from modelo import Base, Contacto,Jugador,Contacto_usuarios,Equipos, ReporteUsuario, SolicitudesTorneo,UserVideos,Torneos,partidos,Equipos,Registro,Messages as Mensajes
from schemas import RegistroBase as clie,LoginRequest, ReporteUsuarioSchema, SolicitudUnirseCreate
from schemas import ContactForm
from schemas import Contactousuers
from modelo import GaleriaEquipo
from schemas import JugadorForm
from schemas import DatosTeams,Message
from modelo import Like, UserVideos
from modelo import SolicitudUnirse
from schemas import Torneo,Partidos,DatosTeams
from typing import List, Optional
from fastapi.middleware.cors import CORSMiddleware
import socketio
import requests
import jwt
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e
from fastapi.staticfiles import StaticFiles
from fastapi import HTTPException
from fastapi import Response
import logging
<<<<<<< HEAD
from sqlalchemy import func, text
import schemas

# 1. Carga las variables de entorno
load_dotenv(dotenv_path='correo.env')
# 2. Define las variables de configuración de correo
MAIL_USERNAME = os.getenv("MAIL_USERNAME")
MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")
MAIL_SERVER = os.getenv("MAIL_SERVER")
MAIL_PORT = int(os.getenv("MAIL_PORT", 587))
=======
from jose import jwt
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta
from sqlalchemy import func
from private_routes import privateroutes
import shutil
import uuid
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e

# 3. Define el resto de tu configuración y tu aplicación
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
env = Environment(loader=FileSystemLoader('.'))
app = FastAPI()

<<<<<<< HEAD
# Resto del código...
app.mount("/imagenes", StaticFiles(directory="imagenes"), name="x")
app.mount("/imagenes_cancha_torneos", StaticFiles(directory="imagenes_cancha_torneos"), name="logospartidos")
app.mount("/imagenescancha", StaticFiles(directory="imagenescancha"), name="imagenescancha")
app.mount("/logos", StaticFiles(directory="logos"), name="logos")
app.mount("/logostorneos", StaticFiles(directory="logostorneos"), name="logostorneos")
app.mount("/logospartidos", StaticFiles(directory="logospartidos"), name="logospartidos")
app.mount("/logosteams", StaticFiles(directory="logosteams"), name="logosteams")
app.mount("/static", StaticFiles(directory="logosteams"), name="static")
app.mount("/media", StaticFiles(directory="media"), name="media")
app.mount("/micarpeta", StaticFiles(directory="micarpeta"), name="micarpeta")
app.mount("/videos", StaticFiles(directory="videos"), name="videos")
=======
app.mount("/images_container/sistema/imagenes", StaticFiles(directory="images_container/sistema/imagenes"), name="imagenes")
app.mount("/images_container/uploads/torneos/cancha_torneos", StaticFiles(directory="images_container/uploads/torneos/cancha_torneos"), name="logospartidos")
app.mount("/images_container/uploads/torneos/logos", StaticFiles(directory="images_container/uploads/torneos/logos"), name="logos")
app.mount("/images_container/uploads/torneos/logos_torneos", StaticFiles(directory="images_container/uploads/torneos/logos_torneos"), name="logostorneos")
app.mount("/images_container/equipos/logospartidos", StaticFiles(directory="images_container/equipos/logospartidos"), name="logospartidos")
app.mount("/images_container/equipos/logosteams", StaticFiles(directory="images_container/equipos/logosteams"), name="logosteams")
app.mount("/images_container/sistema/media", StaticFiles(directory="images_container/sistema/media"), name="media")
app.mount("/images_container/sistema/micarpeta", StaticFiles(directory="images_container/sistema/micarpeta"), name="micarpeta")
app.mount("/images_container/uploads/videos", StaticFiles(directory="images_container/uploads/videos"), name="videos")
app.mount("/videos", StaticFiles(directory="videos"), name="videos")
app.mount("/images_container/uploads/users", StaticFiles(directory="images_container/uploads/users"), name="users")
app.mount("/sistema", StaticFiles(directory="sistema"), name="sistema")



## permisos endpoints

>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e
sio = socketio.AsyncServer(
    cors_allowed_origins=["http://localhost:5173"], 
    async_mode='asgi'
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],  
)
Base.metadata.create_all(bind=engine)
connections: list[WebSocket] = []
load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")

if not SECRET_KEY or not ALGORITHM:
    raise RuntimeError("Faltan variables de entorno")

def enviar_correo_recuperacion(destinatario: str, nombre_usuario: str, codigo: str):
    try:
        print(f"Intentando conectar a {MAIL_SERVER}:{MAIL_PORT}")
        with smtplib.SMTP(MAIL_SERVER, MAIL_PORT) as server:
            print("Conexión SMTP exitosa. Iniciando TLS...")
            server.starttls()
            print("TLS iniciado. Intentando iniciar sesión...")
            server.login(MAIL_USERNAME, MAIL_PASSWORD)
            print("Sesión iniciada. Creando y enviando el correo...")
            
            template = env.get_template("email_template.html")
            html_content = template.render(nombre=nombre_usuario, codigo=codigo)
            msg = MIMEMultipart("alternative")
            msg["Subject"] = "Código de Recuperación de Contraseña"
            msg["From"] = MAIL_USERNAME
            msg["To"] = destinatario
            msg.attach(MIMEText(html_content, "html"))
            
            server.sendmail(MAIL_USERNAME, destinatario, msg.as_string())
            print("Correo enviado exitosamente.")
            return True, None
    except smtplib.SMTPAuthenticationError:
        error_msg = "Error de autenticación: Verifica la App Password y el usuario."
        logging.error(error_msg)
        return False, error_msg
    except smtplib.SMTPServerDisconnected:
        error_msg = "El servidor SMTP se desconectó inesperadamente."
        logging.error(error_msg)
        return False, error_msg
    except smtplib.SMTPException as e:
        error_msg = f"Error SMTP genérico: {e}"
        logging.error(error_msg)
        return False, error_msg
    except Exception as e:
        error_msg = f"Error inesperado: {e}"
        logging.error(error_msg)
        return False, error_msg

# Actualiza el endpoint para usar el nuevo retorno de la función
@app.post("/solicitar_codigo")
async def solicitar_codigo(request: CorreoRequest, db: Session = Depends(get_db)):
    usuario = db.query(Registro).filter(Registro.correo == request.correo).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Si el correo existe, se ha enviado un código de recuperación.")

    # Genera el código y la fecha de expiración
    codigo = str(random.randint(100000, 999999))
    codigo_existente = db.query(CodigoRecuperacion).filter(CodigoRecuperacion.correo == request.correo).first()
    expiracion = datetime.utcnow() + timedelta(minutes=10)
    
    # Guarda o actualiza el código en la base de datos
    if codigo_existente:
        codigo_existente.codigo = codigo
        codigo_existente.expiracion = expiracion
    else:
        nuevo_codigo = CodigoRecuperacion(
            correo=request.correo,
            codigo=codigo,
            expiracion=expiracion
        )
        db.add(nuevo_codigo)
    
    db.commit()

    # Llama a la función de envío de correo
    exito, error_detalle = enviar_correo_recuperacion(request.correo, usuario.nombre, codigo)

    if not exito:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al enviar el correo: {error_detalle}")

    return {"mensaje": "Si el correo existe, se ha enviado un código de recuperación."}
@app.post("/verificar_codigo_recuperacion")
async def verificar_codigo(request: VerificarCodigoRequest, db: Session = Depends(get_db)):
    codigo_db = db.query(CodigoRecuperacion).filter(
        CodigoRecuperacion.correo == request.correo
    ).first()

    if not codigo_db or codigo_db.codigo != request.codigo or not codigo_db.es_valido():
        raise HTTPException(status_code=400, detail="Código inválido o expirado.")

    return {"mensaje": "Código verificado exitosamente."}
# Modifica el endpoint de recuperar_contraseña para que actualice la contraseña
@app.post("/recuperar_contraseña")
async def recuperar_contraseña(request: RecuperarContraseñaRequest, db: Session = Depends(get_db)):
    codigo_db = db.query(CodigoRecuperacion).filter(
        CodigoRecuperacion.correo == request.correo
    ).first()
    
    # Aquí puedes re-validar el código para mayor seguridad, o simplemente continuar
    if not codigo_db or codigo_db.codigo != request.codigo or not codigo_db.es_valido():
        raise HTTPException(status_code=400, detail="Código inválido o expirado.")

    usuario = db.query(Registro).filter(Registro.correo == request.correo).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado.")
    
    # ... resto de tu lógica para actualizar la contraseña y borrar el código
    usuario.contraseña = pwd_context.hash(request.contraseña_nueva)
    db.delete(codigo_db)
    db.commit()

    return {"mensaje": "Contraseña actualizada exitosamente."}
## Endpoint Para Login
@app.post("/iniciar")
async def iniciar_sesion(login: LoginRequest, response: Response, db: Session = Depends(get_db)):

    cliente = db.query(Registro).filter(Registro.correo == login.correo).first()
    
    if not cliente:     
        raise HTTPException(status_code=400, detail="Usuario no existe")
    
    if not bcrypt.checkpw(login.contraseña.encode('utf-8'), cliente.contraseña.encode('utf-8')):
        raise HTTPException(status_code=400, detail="Contraseña incorrecta")
    
    #  Definir tiempos y datos PRIMERO
    access_token_expires = timedelta(minutes=60)
    expire = datetime.utcnow() + access_token_expires
    
    # Crear el payload
    payload = {"sub": cliente.correo, "exp": expire}
    
    #  Generar el token usando el payload ya definido
    token_generado = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    
    #  Configurar la Cookie en la respuesta
    response.set_cookie(
        key="access_token", 
        value=token_generado, 
        httponly=True,  
        max_age=3600,   
        samesite="lax", 
        secure=False    # Cambiar a True si usas HTTPS (producción)
    )

    return {
        "documento": cliente.documento,
        "nombreUsuario": cliente.nombre,
        "correo": cliente.correo,
        "ciudad": cliente.ciudad,
        "descripcion": cliente.descripcion,
        "fechaNacimiento": cliente.fecha_nacimiento,
        "imagen" : cliente.imagen,
        "celular" : cliente.celular,
        "Edad" : cliente.Edad,
        "posicion" : cliente.posicion,
        "equiposTiene": cliente.equipo_tiene,
    }
    
## Endpoint Para Registrar usuarios
<<<<<<< HEAD
import random
@app.post("/insertarc", response_model=clie)
async def registrar_cliente(
=======

@app.post("/insertarc", response_model=clie)
async def registrar_cliente(
    documento: int = Form(...),
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e
    fecha_nacimiento: str = Form(...),
    nombre: str = Form(...),
    ciudad: str = Form(...),
    descripcion: str = Form(...),
    correo: str = Form(...),
    contraseña: str = Form(...),
    file: UploadFile = File(None),
    celular: str = Form(...),
    Edad: int = Form(...),
    posicion: str = Form(...),
    equipos_tiene: Optional[int] = Form(None),
    db: Session = Depends(get_db)
):
<<<<<<< HEAD
    # -------------------------------
    # Generar documento único
    # -------------------------------
    documento = None
    for _ in range(10):  # intentar 10 veces
        numero_aleatorio = random.randint(10000000, 99999999)
        if not db.query(Registro).filter(Registro.documento == numero_aleatorio).first():
            documento = numero_aleatorio
            break
=======
    # Validaciones de existencia
    cliente_existente = db.query(Registro).filter(Registro.correo == correo).first()
    Name_Exist = db.query(Registro).filter(Registro.nombre == nombre).first()
    documento_existente = db.query(Registro).filter(Registro.documento == documento).first()
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e

    if not documento:
        raise HTTPException(status_code=500, detail="No se pudo generar un documento único")

    # Validaciones existentes
    if db.query(Registro).filter(Registro.correo == correo).first():
        raise HTTPException(status_code=400, detail="El correo ya está registrado")
<<<<<<< HEAD
    
    if file and file.content_type not in ["image/jpeg", "image/png", "image/gif", "image/bmp", "image/svg+xml", "image/webp"]:
        raise HTTPException(status_code=400, detail="Formato de archivo no soportado")

    # Guardar imagen
=======
    if Name_Exist:
        raise HTTPException(status_code=400, detail="El Nombre Ya Esta Registrado")
    if documento_existente:
        raise HTTPException(status_code=400, detail="El documento ya está registrado")
    
    if file and file.content_type not in ["image/jpeg", "image/png", "image/gif", "image/bmp", "image/svg+xml", "image/webp"]:
        raise HTTPException(status_code=400, detail="Formato de archivo no soportado")
    
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e
    ruta_Imagen = None
    if file:
        # Definimos la ruta de la carpeta 
        folder_path = os.path.join("images_container", "uploads", "users")
        
        # Creamos la estructura completa de carpetas
        os.makedirs(folder_path, exist_ok=True)
        
        # Generamos un nombre único para evitar sobrescribir archivos
        nombre_archivo = f"{uuid.uuid4()}_{file.filename}"
        file_location = os.path.join(folder_path, nombre_archivo)

        # Guardamos el archivo físicamente
        with open(file_location, "wb") as buffer:
            buffer.write(await file.read())
        
        # Guardamos la ruta relativa para que el Frontend la acceda vía el mount
        ruta_Imagen = f"images_container/uploads/users/{nombre_archivo}"
    else:
        # Asignar una imagen por defecto si no suben nada
        ruta_Imagen = "sistema/image.png"

    # Encriptación de contraseña
    encriptacion = bcrypt.hashpw(contraseña.encode('utf-8'), bcrypt.gensalt())

    #  Creación del nuevo cliente
    nuevo_cliente = Registro(
        documento=str(documento),
        descripcion=descripcion,
        celular=celular,
        fecha_nacimiento=fecha_nacimiento,
        nombre=nombre,
        correo=correo,
        ciudad=ciudad,
        Edad=Edad,
        posicion=posicion,
        contraseña=encriptacion.decode('utf-8'),
        imagen=ruta_Imagen,
<<<<<<< HEAD
        equipo_tiene=equipos_tiene
    )

=======
        equipo_tiene=equipos_tiene 
    )

    #  Creación de datos de contacto
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e
    datos_contacto_usuario = Contacto_usuarios(
        nombre=nombre,
        email=correo,
        celular=celular,
<<<<<<< HEAD
        usuario_documento=str(documento)
    )

=======
        usuario_documento=documento
    )
    
    
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e
    db.add(nuevo_cliente)
    db.add(datos_contacto_usuario)
    db.commit()
    db.refresh(nuevo_cliente)

    return nuevo_cliente
@app.post("/pqrs", response_model=schemas.PQRSResponse)
def crear_pqrs(pqrs: schemas.PQRSCreate, db: Session = Depends(get_db)):
    # Verificar si el usuario existe
    usuario = db.query(modelo.Registro).filter_by(documento=pqrs.documento_usuario).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Crear la nueva PQRS
    nueva_pqrs = modelo.PQRS(
        id=str(uuid.uuid4()),  # Generar un ID único
        documento_usuario=pqrs.documento_usuario,
        tipo=pqrs.tipo,
        comentario=pqrs.comentario,
        fecha_radicacion=pqrs.fecha_radicacion,
        respuesta="No hay respuesta aún"  # Campo de respuesta predeterminado
    )

    # Añadir y guardar la PQRS en la base de datos
    db.add(nueva_pqrs)
    db.commit()
    db.refresh(nueva_pqrs)

    return nueva_pqrs


#endpoint para ver los videos
<<<<<<< HEAD
from sqlalchemy.orm import joinedload

from sqlalchemy.orm import joinedload
from modelo import UserVideos, Like
@app.get("/listarvideos_user")
async def listar_videos2(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
=======
@app.get("/listarvideos")
async def listar_videos(db: Session = Depends(get_db)):
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e
    lista_videos = (
        db.query(UserVideos)
        .options(joinedload(UserVideos.usuario))
        .order_by(UserVideos.id.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

    if not lista_videos:
        raise HTTPException(status_code=404, detail="No hay videos todavía")

    return [
        {
            "id": video.id,
            "url": video.url,
            "documento": video.usuario.documento,
            "uploaderName": video.usuario.nombre if video.usuario else "Desconocido",
            "uploaderProfilePic": video.usuario.imagen if video.usuario and video.usuario.imagen else "default.png",
            "description": video.descripcion if video.descripcion else "Sin descripción",
            "likes": db.query(Like).filter(Like.video_id == video.id).count(),
        }
        for video in lista_videos
    ]

@app.get("/listarvideos")
async def listar_videos(
    skip: int = 0,
    limit: int = 10,
    usuario_documento: Optional[str] = None, # Parámetro opcional para el usuario
    db: Session = Depends(get_db)
):
    lista_videos = (
        db.query(UserVideos)
        .options(joinedload(UserVideos.usuario))
        .order_by(UserVideos.id.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

    if not lista_videos:
        raise HTTPException(status_code=404, detail="No hay videos todavía")

    # Lista para almacenar los resultados
    videos_con_likes = []
    
    for video in lista_videos:
        # Contar los likes
        total_likes = db.query(Like).filter(Like.video_id == video.id).count()
        
        # Verificar si el usuario actual le dio like
        # Esto solo se hace si se proporciona un usuario_documento
        liked_by_user = False
        if usuario_documento:
            like_existente = db.query(Like).filter(
                Like.video_id == video.id,
                Like.usuario_id == usuario_documento
            ).first()
            if like_existente:
                liked_by_user = True
        
        # Crear un diccionario con la información del video
        videos_con_likes.append({
            "id": video.id,
            "url": video.url,
            "documento": video.usuario.documento if video.usuario else "Desconocido",
            "uploaderName": video.usuario.nombre if video.usuario else "Desconocido",
            "uploaderProfilePic": video.usuario.imagen if video.usuario and video.usuario.imagen else "default.png",
            "description": video.descripcion if video.descripcion else "Sin descripción",
            "likes": total_likes,
            "liked_by_user": liked_by_user # Añade el nuevo campo booleano
        })

    return videos_con_likes
@app.get("/videos/{video_id}")
async def get_video_by_id(
    video_id: int,
    usuario_documento: Optional[str] = None,
    db: Session = Depends(get_db)
):
    video = db.query(UserVideos).options(joinedload(UserVideos.usuario)).filter(UserVideos.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Video no encontrado")

    total_likes = db.query(Like).filter(Like.video_id == video_id).count()
    
    liked_by_user = False
    if usuario_documento:
        like_existente = db.query(Like).filter(
            Like.video_id == video_id,
            Like.usuario_id == usuario_documento
        ).first()
        if like_existente:
            liked_by_user = True
            
    return {
        "id": video.id,
        "url": video.url,
        "documento": video.usuario.documento if video.usuario else "Desconocido",
        "uploaderName": video.usuario.nombre if video.usuario else "Desconocido",
        "uploaderProfilePic": video.usuario.imagen if video.usuario and video.usuario.imagen else "default.png",
        "description": video.descripcion if video.descripcion else "Sin descripción",
        "likes": total_likes,
        "liked_by_user": liked_by_user
    }
@app.delete("/eliminarvideo/{video_id}")
async def eliminar_video(video_id: int, db: Session = Depends(get_db)):
    video = db.query(UserVideos).filter(UserVideos.id == video_id).first()

    if not video:
        raise HTTPException(status_code=404, detail="Video no encontrado")

    db.delete(video)
    db.commit()

    return {"message": "Video eliminado correctamente"}
@app.get("/listarvideosdef/{documento}")
async def listar_videos_por_documento(
    documento: str, skip: int = 0, limit: int = 10, db: Session = Depends(get_db)
):
    lista_videos = (
        db.query(UserVideos)
        .filter(UserVideos.usuario_documento == documento)
        .order_by(UserVideos.fecha_subida.desc()) # ✅ Ordena por fecha más reciente
        .offset(skip)
        .limit(limit)
        .options(joinedload(UserVideos.usuario))
        .all()
    )

    if not lista_videos:
        # En el caso de scroll infinito, es mejor devolver una lista vacía
        # en lugar de un error 404, para indicar que no hay más videos.
        return []

    return [
        {
            "id": video.id,
            "url": video.url,
            "uploaderName": video.usuario.nombre if video.usuario else "Desconocido",
            "uploaderProfilePic": video.usuario.imagen if video.usuario and video.usuario.imagen else "default.png",
            "description": video.descripcion.strip() if video.descripcion else "Sin descripción",
            "likes": db.query(Like).filter(Like.video_id == video.id).count(),
            "fecha": video.fecha_subida,
        }
        for video in lista_videos
    ]
# ... importaciones existentes
@app.post("/likes/{video_id}/{usuario_id}")
async def toggle_like(video_id: int, usuario_id: str, db: Session = Depends(get_db)):
    video = db.query(UserVideos).filter(UserVideos.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Video no encontrado")
    like_existente = db.query(Like).filter(Like.video_id == video_id, Like.usuario_id == usuario_id).first()

    if like_existente:
        db.delete(like_existente)
        mensaje = "Like eliminado"
    else:
        nuevo_like = Like(video_id=video_id, usuario_id=usuario_id)
        db.add(nuevo_like)
        mensaje = "Like agregado"

    db.commit()

    total_likes = db.query(Like).filter(Like.video_id == video_id).count()

    return {"message": mensaje, "likes": total_likes}

@app.get("/listarvideosdeusuario")
async def listar_videos_de_usuario(
    usuario_documento: str,
    skip: int = 0,
    limit: int = 10,
    usuario_documento_viewer: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Lista videos de un usuario específico con paginación.
    Permite verificar si el usuario actual ha dado like.
    """
    lista_videos = (
        db.query(UserVideos)
        .options(joinedload(UserVideos.usuario))
        .filter(UserVideos.usuario_documento == usuario_documento)
        .order_by(UserVideos.id.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

    if not lista_videos:
        raise HTTPException(status_code=404, detail="No hay videos de este usuario.")

    videos_con_likes = []
    for video in lista_videos:
        total_likes = db.query(Like).filter(Like.video_id == video.id).count()
        
        liked_by_user = False
        if usuario_documento_viewer:
            like_existente = db.query(Like).filter(
                Like.video_id == video.id,
                Like.usuario_id == usuario_documento_viewer
            ).first()
            if like_existente:
                liked_by_user = True
        
        videos_con_likes.append({
            "id": video.id,
            "url": video.url,
            "documento": video.usuario.documento if video.usuario else "Desconocido",   
            "uploaderName": video.usuario.nombre if video.usuario else "Desconocido",
            "uploaderProfilePic": video.usuario.imagen if video.usuario and video.usuario.imagen else "default.png",
            "description": video.descripcion if video.descripcion else "Sin descripción",
            "likes": total_likes,
            "liked_by_user": liked_by_user
        })

    return videos_con_likes     
@app.get("/like/{video_id}")
async def contar_likes(video_id: int, db: Session = Depends(get_db)):
    total_likes = db.query(Like).filter(Like.video_id == video_id).count()
    return {"video_id": video_id, "likes": total_likes}


@app.post("/reportar_video/{video_id}")
async def reportar_video(video_id: int, reporte: ReporteCreate, db: Session = Depends(get_db)):
    # Verificar si el video existe
    video = db.query(UserVideos).filter(UserVideos.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Video no encontrado")

        # Crear un nuevo reporte con el usuario que está reportando el video
    nuevo_reporte = VideoReport(
        video_id=video_id,
        motivo=reporte.motivo,
        descripcion=reporte.descripcion,
        usuario_documento=reporte.usuario_documento  # Aquí se incluye el documento del reportante
    )
    
    # Agregar el reporte a la base de datos
    db.add(nuevo_reporte)
    db.commit()
    db.refresh(nuevo_reporte)

    return {"message": "Reporte recibido exitosamente"}

## Endpoint Para Enviar el Formulario De contacto
@app.post("/contacto/")
async def crear_contacto(form_data: ContactForm, db: Session = Depends(get_db)):

    nuevo_contacto = Contacto(
        nombre=form_data.nombre,
        queja_reclamo_quest=form_data.queja_reclamo_quest,
        email=form_data.email,
        celular=form_data.celular,
        comentario=form_data.comentario,
        fecha_radicacion = form_data.fecha_radicacion,
        ciudad = form_data.ciudad
    )


    db.add(nuevo_contacto)
    db.commit()
    db.refresh(nuevo_contacto)  
    
    return {"message": "Formulario enviado correctamente", "data": nuevo_contacto}

@app.get("/api/usuario/{user_id}", response_model=clie) 
def obtener_usuario(user_id: int, db: Session = Depends(get_db)):
    usuario = db.query(Registro).filter(Registro.documento == user_id).first()
    if usuario is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    return {
        "documento": usuario.documento,
        "nombre": usuario.nombre,
        "ciudad": usuario.ciudad,
        "descripcion": usuario.descripcion,
        "celular": usuario.celular,
        "correo": usuario.correo,
        "contraseña": usuario.contraseña,
        "fecha_nacimiento": usuario.fecha_nacimiento,
        "Edad": usuario.Edad,
        "posicion": usuario.posicion,
        "imagen": usuario.imagen,
        "equipos_tiene": usuario.equipo_tiene  # Cambio aquí
    }

<<<<<<< HEAD
from fastapi import FastAPI, Form, File, UploadFile, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
import os
import shutil
=======




>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e

## Endpoint Para Crear la tabla de datos basicos apartir de las pqrs del usuario
@app.post("/contactos/")
async def crear_contacto(form_data: Contactousuers, db: Session = Depends(get_db)):

    nuevo_contacto = Contacto_usuarios(
        nombre=form_data.nombre,
        email=form_data.email,
        celular=form_data.celular,
    )
  
    db.add(nuevo_contacto)
    db.commit()
    db.refresh(nuevo_contacto) 
    
    return {"message": "Formulario enviado correctamente", "data": nuevo_contacto}

@app.post("/jugadores/")
async def crear_jugador(form_data: JugadorForm, db: Session = Depends(get_db)):
    nuevo_jugador = Jugador(
        nombre=form_data.nombre,
        Edad=form_data.Edad,
        posicion=form_data.posicion,
        email=form_data.email,
        celular=form_data.celular,
        equipo=form_data.equipo,
    )
    db.add(nuevo_jugador)
    db.commit()
    db.refresh(nuevo_jugador)
    
    return {"message": "Formulario Enviado correctamente En pocas horas Recibira Notificaciones de su Solicitud", "data": nuevo_jugador}

## Endpoint Para Crear los Equipos
@app.get("/equipos/{id_equipo}/info")
async def obtener_info_equipo(id_equipo: int, db: Session = Depends(get_db)):
    equipo = db.query(Equipos).filter(Equipos.Id_team == id_equipo).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")

    # Obtener el líder del equipo
    registro_lider = db.query(Registro).filter(Registro.documento == equipo.capitan.documento).first()

    lider = {
        "nombre": equipo.capitan.nombre,
        "documento": equipo.capitan.documento,
        "logo": registro_lider.imagen if registro_lider else None
    } if equipo.capitan else None

    # Obtener los miembros del equipo, excluyendo al líder
    miembros = (
        db.query(Registro)
        .filter(Registro.equipo_tiene == id_equipo, Registro.documento != equipo.capitan.documento)
        .all()
    )

    miembros_info = [
        {
            "nombre": miembro.nombre,
            "documento": miembro.documento,
            "logo": miembro.imagen
        }
        for miembro in miembros
    ]

    # Contar cantidad de integrantes (incluyendo al líder)
    cantidad_integrantes = len(miembros) + (1 if lider else 0)

    return {
        "equipo": {
            "nivel": equipo.nivel,
            "puntos":equipo.puntos,
            "id_team": equipo.Id_team,
            "nombreteam": equipo.nombreteam,
            "Descripcion": equipo.Descripcion,
            "logoTeam": equipo.logoTeam,
            "Id_team" : equipo.Id_team
        },
        "lider": lider,
        "miembros": miembros_info,
        "cantidad_integrantes": cantidad_integrantes
    }


@app.get("/equipos/{id_equipo}/detalle/", response_model=dict)
async def obtener_equipo_detalle(id_equipo: int, db: Session = Depends(get_db)):
    """
    Obtiene los detalles completos de un equipo, incluyendo la información
    básica del equipo y una lista de sus miembros (excluyendo al capitán).
    
    Se asume la existencia de las clases Equipos y Registro y la función get_db.
    """
    # 1. Obtener el equipo de la base de datos
    equipo = db.query(Equipos).filter(Equipos.Id_team == id_equipo).first()
    
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")

    # Guardar el documento del capitán para excluirlo de la lista de miembros
    documento_capitan = equipo.capitan_documento

    # 2. Obtener los miembros del equipo (excluyendo al capitán)
    # Asumo que 'Registro' contiene a todos los usuarios, incluyendo el capitán,
    # y que 'equipo_tiene' es la FK al equipo.
    miembros = db.query(Registro).filter(
        Registro.equipo_tiene == id_equipo, 
        Registro.documento != documento_capitan
    ).all()

    # 3. Construir la respuesta
    return {
        "equipo": {
            "id": equipo.Id_team,
            "nombre": equipo.nombreteam,
            "descripcion": equipo.Descripcion,
            "numeropeople": equipo.numeropeople,
            "capitan": equipo.capitanteam,
            "requisitos_join": equipo.requisitos_join,  # <-- CAMPO SOLICITADO AGREGADO AQUÍ
            "ubicacion": equipo.location,
            "logo": equipo.logoTeam,
            "puntos": equipo.puntos,
            "nivel": equipo.nivel
        },
        "miembros": [
            {
                "nombre": miembro.nombre,
                "documento": miembro.documento,
                "imagen": miembro.imagen,
                "fecha_nacimiento": miembro.fecha_nacimiento
            } for miembro in miembros
        ]
    }

@app.post("/equipos/salir")
async def salir_equipo(
    documento_user: str = Form(...),  # Cambié int -> str porque en el modelo es String(50)
    db: Session = Depends(get_db)
):
    # Verificar si el usuario existe
    usuario = db.query(Registro).filter(Registro.documento == documento_user).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Verificar si el usuario está en un equipo
    if usuario.equipo_tiene == 0:
        raise HTTPException(status_code=400, detail="El usuario no pertenece a ningún equipo")

    # Eliminar la relación con el equipo
    usuario.equipo_tiene = 0  # Cambiar a 0 en lugar de None
    db.commit()

    return {"mensaje": f"{usuario.nombre} ha salido del equipo"}
@app.post("/equipos/{id_team}/expulsar/{documento_miembro}")
async def expulsar_miembro(id_team: int, documento_miembro: str, db: Session = Depends(get_db)):
    # 1. Buscar al usuario en la base de datos
    usuario = db.query(Registro).filter(Registro.documento == documento_miembro).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # 2. Validar si el usuario pertenece al equipo
    if usuario.equipo_tiene != id_team:
        raise HTTPException(status_code=400, detail="El usuario no pertenece a este equipo")

    # 3. Cargar el equipo para actualizar 'numeropeople'
    equipo = db.query(Equipos).filter(Equipos.Id_team == id_team).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="No se encontró el equipo")

    # 4. Actualizar el estado del usuario para indicar que ya no tiene equipo
    usuario.equipo_tiene = 0  # Sin equipo
    
    # 5. Decrementar el número de personas del equipo
    if equipo.numeropeople > 0:
        equipo.numeropeople -= 1  # ➖ Decrementa en 1

    db.commit()  # Guarda los cambios del usuario y del equipo

    # 6. Crear la notificación
    notificacion = NotificacionEquipoBase(
        id_equipo=id_team,
        documento_usuario=documento_miembro,
        descripcion="Ha sido eliminado del equipo"
    )
    crear_notificacion_equipo(notificacion, db)

    # 7. 🎯 SOLUCIÓN: Usar el mismo sistema de WebSockets interno de FastAPI
    # Notificar a todas las conexiones activas sobre la expulsión
    for connection in connections:
        try:
            await connection.send_text(f"expulsion:{documento_miembro}:{usuario.nombre}")
        except Exception as e:
            # Si la conexión falló, la removemos de la lista
            print(f"Error enviando mensaje WebSocket: {e}")
            try:
                connections.remove(connection)
            except:
                pass

    return {
        "mensaje": f"El usuario {usuario.nombre} ha sido expulsado del equipo y el conteo de miembros ha sido actualizado",
        "nuevo_numero_miembros": equipo.numeropeople
    }
@app.get("/equipos/{id_equipo}/estado_solicitud")
async def verificar_estado_solicitud(id_equipo: int, documento_usuario: str, db: Session = Depends(get_db)):
    """Verifica si un usuario ya ha enviado una solicitud a un equipo específico."""
    solicitud_existente = db.query(SolicitudesIngreso).filter(
        SolicitudesIngreso.id_equipo == id_equipo,
        SolicitudesIngreso.documento_usuario == documento_usuario,
        SolicitudesIngreso.estado == 'pendiente'
    ).first()

    if solicitud_existente:
        return {"estado": "enviada", "id_solicitud": solicitud_existente.id}
    else:
        return {"estado": "no_enviada"}
@app.post("/equipos/{id_equipo}/solicitar_union")
async def solicitar_union(id_equipo: int, solicitud: SolicitudUnion, db: Session = Depends(get_db)):
    """Permite a un usuario solicitar unirse a un equipo."""
    # Verificar si ya existe una solicitud pendiente para el mismo usuario y equipo
    solicitud_existente = db.query(SolicitudesIngreso).filter(
        SolicitudesIngreso.id_equipo == id_equipo,
        SolicitudesIngreso.documento_usuario == solicitud.documento_usuario,
        SolicitudesIngreso.estado == 'pendiente'
    ).first()

    if solicitud_existente:
        raise HTTPException(status_code=400, detail="Ya has enviado una solicitud a este equipo. Espera la respuesta.")

    # Verificar si el usuario ya tiene un equipo asignado
    usuario = db.query(Registro).filter(Registro.documento == solicitud.documento_usuario).first()
    if usuario and usuario.equipo_tiene != 0:
        raise HTTPException(status_code=400, detail="Ya perteneces a un equipo, no puedes enviar más solicitudes.")

    # Crear la nueva solicitud
    nueva_solicitud = SolicitudesIngreso(
        documento_usuario=solicitud.documento_usuario,
        id_equipo=id_equipo,
        estado='pendiente',
        fecha_solicitud=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    db.add(nueva_solicitud)
    db.commit()
    db.refresh(nueva_solicitud)

    return {"mensaje": "Solicitud enviada con éxito", "id_solicitud": nueva_solicitud.id}
@app.delete("/solicitudes/{id_solicitud}/cancelar")
async def cancelar_solicitud(id_solicitud: int, documento_usuario: str, db: Session = Depends(get_db)):
    """Permite a un usuario cancelar una solicitud de unión pendiente."""
    solicitud = db.query(SolicitudesIngreso).filter(
        SolicitudesIngreso.id == id_solicitud,
        SolicitudesIngreso.documento_usuario == documento_usuario,
        SolicitudesIngreso.estado == 'pendiente'
    ).first()

    if not solicitud:
        raise HTTPException(status_code=404, detail="Solicitud no encontrada o ya no está pendiente.")

    # Eliminar la solicitud
    db.delete(solicitud)
    db.commit()

    return {"mensaje": "Solicitud cancelada con éxito."}


@app.get("/equipos/{id_equipo}/solicitudes_pendientes")
async def obtener_solicitudes_pendientes(id_equipo: int, db: Session = Depends(get_db)):
    solicitudes = db.query(
        SolicitudesIngreso.id.label("id_solicitud"),
        SolicitudesIngreso.documento_usuario,
        SolicitudesIngreso.fecha_solicitud,
        Registro.nombre.label("nombre_usuario"),
        Registro.imagen.label("logo_usuario")
    ).join(
        Registro, SolicitudesIngreso.documento_usuario == Registro.documento
    ).filter(
        SolicitudesIngreso.id_equipo == id_equipo,
        SolicitudesIngreso.estado == "pendiente",
        Registro.equipo_tiene == 0  # Solo usuarios sin equipo
    ).all()

    resultado = []
    for solicitud in solicitudes:
        resultado.append({
            "id_solicitud": solicitud.id_solicitud,
            "documento_usuario": solicitud.documento_usuario,
            "fecha_solicitud": solicitud.fecha_solicitud,
            "nombre_usuario": solicitud.nombre_usuario,
            "logo_usuario": solicitud.logo_usuario
        })

    return {"solicitudes": resultado}

def crear_notificacion_equipo(notificacion: NotificacionEquipoBase, db: Session):
    nueva_notificacion = NotificacionesEquipo(
        id_equipo=notificacion.id_equipo,
        documento_usuario=notificacion.documento_usuario,
        descripcion=notificacion.descripcion,
    )
    db.add(nueva_notificacion)
    db.commit()
    db.refresh(nueva_notificacion)
    return nueva_notificacion

NOTIFICACIONES_POR_PAGINA = 20

@app.get("/equipos/{id_equipo}/notificaciones")
def obtener_notificaciones_equipo(
    id_equipo: int,
    skip: int = 0, # <-- Nuevo: número de elementos a saltar (offset)
    limit: int = NOTIFICACIONES_POR_PAGINA, # <-- Nuevo: máximo de elementos a retornar (limit)
    db: Session = Depends(get_db)
):
    # Asegúrate de que el límite no exceda un máximo razonable para evitar abusos
    limit = min(limit, 100) 

    notificaciones = (
        db.query(NotificacionesEquipo)
        .filter(NotificacionesEquipo.id_equipo == id_equipo)
        .order_by(NotificacionesEquipo.fecha.desc())
        .offset(skip)  # <-- Aplicar offset
        .limit(limit)   # <-- Aplicar limit
        .all()
    )

    resultado = []

    for notif in notificaciones:
        usuario = db.query(Registro).filter(Registro.documento == notif.documento_usuario).first()

        resultado.append({
            "id": notif.id,
            "id_equipo": notif.id_equipo,
            "documento_usuario": notif.documento_usuario,
            "descripcion": notif.descripcion,
            "fecha": notif.fecha,
            "usuario": {
                "nombre": usuario.nombre if usuario else None,
                "documento": usuario.documento if usuario else notif.documento_usuario,
                "logo": usuario.imagen if usuario else None
            }
        })  
    hay_mas = len(resultado) == limit
    return {
        "notificaciones": resultado,
        "hay_mas": hay_mas
    }
@app.post("/solicitudes_ingreso/{id_solicitud}/aceptar")
async def aceptar_solicitud_ingreso(id_solicitud: int, db: Session = Depends(get_db)):
    solicitud = db.query(SolicitudesIngreso).filter(SolicitudesIngreso.id == id_solicitud).first()
    if not solicitud:
        raise HTTPException(status_code=404, detail="No se encontró la solicitud")

    usuario = db.query(Registro).filter(Registro.documento == solicitud.documento_usuario).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="No se encontró el usuario")

    if usuario.equipo_tiene and usuario.equipo_tiene != 0:
        raise HTTPException(status_code=400, detail="El usuario ya pertenece a un equipo")

    # Guarda los datos que vas a usar luego, ANTES de eliminar
    id_equipo = solicitud.id_equipo
    documento_usuario = solicitud.documento_usuario

    # PASO 1: Cargar el equipo para actualizar 'numeropeople'
    equipo = db.query(Equipos).filter(Equipos.Id_team == id_equipo).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="No se encontró el equipo asociado a la solicitud")

    # Asignar equipo al usuario
    usuario.equipo_tiene = id_equipo
    
    # PASO 2: Incrementar el número de personas del equipo
    equipo.numeropeople += 1  # ➕ Incrementa en 1
    
    db.commit() # Realiza el commit de los cambios en usuario y equipo

    # Eliminar solicitudes (incluyendo la actual) menos rechazadas
    db.query(SolicitudesIngreso).filter(
        SolicitudesIngreso.documento_usuario == documento_usuario,
        SolicitudesIngreso.estado != "rechazada"
    ).delete(synchronize_session=False)
    db.commit()

    # Crear notificación
    notificacion = NotificacionEquipoBase(
        id_equipo=id_equipo,
        documento_usuario=documento_usuario,
        descripcion="Ha sido aceptado en el equipo"
    )
    crear_notificacion_equipo(notificacion, db)

    # Notificación WebSocket
    for connection in connections:
        await connection.send_text(f"Nuevo integrante: {usuario.nombre}")

    return {
        "mensaje": "Solicitud aceptada, equipo asignado, conteo de miembros actualizado y todas sus solicitudes eliminadas (excepto las rechazadas)",
        "usuario": usuario.nombre,
        "nuevo_numero_miembros": equipo.numeropeople # Opcional: muestra el nuevo conteo
    }


@app.get("/usuarios/{documento}/estado_equipo")
async def verificar_estado_equipo(documento: str, db: Session = Depends(get_db)):
    usuario = db.query(Registro).filter(Registro.documento == documento).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    return {"equipo_tiene": usuario.equipo_tiene}

## Endpoint para listar los equipos
@app.get("/listarteams", response_model=list[DatosTeams])
async def listar_equipos(db: Session = Depends(get_db)):
    equipos = db.query(Equipos).all()
    
    if not equipos:
        raise HTTPException(status_code=404, detail="⚠️ No hay equipos registrados aún")

    return equipos

@app.get("/equipos/{id_equipo}/integrantes")
async def contar_integrantes(id_equipo: int, db: Session = Depends(get_db)):
    equipo = db.query(Equipos).filter(Equipos.Id_team == id_equipo).first()

    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")

    # Contar todos los miembros asociados al equipo
    conteo = db.query(Registro).filter(
        Registro.equipo_tiene == id_equipo
    ).count()

    return conteo
def actualizar_puntos_nivel_equipo(id_equipo: int, db: Session):
    equipo = db.query(Equipos).filter(Equipos.Id_team == id_equipo).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")

    partidos_ganados = db.query(partidos).filter(partidos.ganador == id_equipo).count()
    puntos = partidos_ganados * 100

    if puntos > 5000:
        nivel = 4
    elif puntos > 2000:
        nivel = 3
    elif puntos > 500:
        nivel = 2
    else:
        nivel = 1

    equipo.puntos = puntos
    equipo.nivel = nivel
    db.commit()
    db.refresh(equipo)

    return equipo
@app.put("/equipos/{id_equipo}/actualizar_puntos_nivel")
async def actualizar_puntos_y_nivel(id_equipo: int, db: Session = Depends(get_db)):
    equipo = actualizar_puntos_nivel_equipo(id_equipo, db)
    return {
        "mensaje": f"Puntos y nivel actualizados para el equipo '{equipo.nombreteam}'",
        "partidos_ganados": equipo.puntos // 100,
        "puntos": equipo.puntos,
        "nivel": equipo.nivel
    }

@app.get("/actualizar_puntos_nivel/{id_equipo}")
def actualizar_puntos_y_nivel(id_equipo: int, db: Session = Depends(get_db)):
    equipo = db.query(Equipos).filter(Equipos.Id_team == id_equipo).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")

    # Obtener todos los partidos donde el equipo fue local o visitante
    partidos_equipo = db.query(partidos).filter(
        (partidos.equipo_local == id_equipo) |
        (partidos.equipo_visitante == id_equipo)
    ).all()

    puntos = 0
    for partido in partidos_equipo:
        if partido.ganador == id_equipo:
            puntos += 200
        else:
            puntos -= 100

    # Actualizar puntos y nivel
    equipo.puntos = puntos if puntos > 0 else 0  # No permitir puntos negativos

    if equipo.puntos >= 5000:
        equipo.nivel = 4
    elif equipo.puntos >= 2500:
        equipo.nivel = 3
    elif equipo.puntos >= 900:
        equipo.nivel = 2
    else:
        equipo.nivel = 1

    db.commit()
    db.refresh(equipo)
    return {
        "id_equipo": equipo.Id_team,
        "nombre": equipo.nombreteam,
        "puntos_actualizados": equipo.puntos,
        "nivel_actualizado": equipo.nivel,
        "partidos_totales": len(partidos_equipo)
    }


#equipo actualizar------

@app.put("/usuario/actualizar-foto")
async def actualizar_foto_perfil(
    correo: str,  # El correo se enviará en el cuerpo de la solicitud
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Busca el usuario por correo
    usuario = db.query(Registro).filter(Registro.correo == correo).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    # Verifica el formato de archivo
    if file.content_type not in ["image/jpeg", "image/png", "image/gif", "image/bmp", "image/svg+xml", "image/webp"]:
        raise HTTPException(status_code=400, detail="Formato de archivo no soportado")
    # Guarda el archivo
    file_location = f"micarpeta/{file.filename}"
    os.makedirs("micarpeta", exist_ok=True)
    with open(file_location, "wb") as buffer:
        buffer.write(await file.read())

    # Actualiza la foto de perfil
    usuario.imagen = file_location
    db.commit()
    db.refresh(usuario)
    return {"message": "Foto de perfil actualizada", "ruta": file_location}
@app.get("/equipos/{id_equipo}/lider", response_model=dict)
async def obtener_lider_equipo(id_equipo: int, db: Session = Depends(get_db)):
    # Primero actualiza puntos y nivel
    actualizar_puntos_nivel_equipo(id_equipo, db)

    equipo = db.query(Equipos).filter(Equipos.Id_team == id_equipo).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")
    
    if not equipo.capitan:
        raise HTTPException(status_code=404, detail="Líder del equipo no encontrado en la base de datos")
    
    registro = db.query(Registro).filter(
        Registro.equipo_tiene == id_equipo,
        Registro.documento == equipo.capitan.documento
    ).first()
    
    return {
        "lider": {
            "nombre": equipo.capitan.nombre,
            "documento": equipo.capitan.documento,
            "correo": equipo.capitan.correo,
            "telefono": equipo.capitan.celular,
            "imagen": registro.imagen if registro else None,
            "fecha_nacimiento": registro.fecha_nacimiento if registro else None
        }
    }



@app.get("/es_lider/{documento}")
def verificar_si_es_lider(documento: int, db: Session = Depends(get_db)):
    # Verificar si hay un equipo donde el documento sea el del capitán
    equipo = db.query(Equipos).filter(Equipos.capitan_documento == documento).first()
    
    return {"esLider": equipo is not None}
@app.delete("   {id_equipo}")
async def eliminar_equipo(id_equipo: int, db: Session = Depends(get_db)):
    equipo = db.query(Equipos).filter(Equipos.Id_team == id_equipo).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")

    # Eliminar publicaciones de la galería asociadas al equipo
    db.query(GaleriaEquipo).filter(GaleriaEquipo.id_team == id_equipo).delete(synchronize_session=False)

    # Eliminar solicitudes asociadas al equipo
    db.query(SolicitudesIngreso).filter(SolicitudesIngreso.id_equipo == id_equipo).delete(synchronize_session=False)

    # Desasociar miembros del equipo (poner equipo_tiene en 0)
    db.query(Registro).filter(Registro.equipo_tiene == id_equipo).update(
        {Registro.equipo_tiene: 0}, synchronize_session=False
    )

    # Ahora sí se puede eliminar el equipo sin errores
    db.delete(equipo)
    db.commit()

    return {
        "mensaje": f"✅ El equipo '{equipo.nombreteam}' fue eliminado, junto con sus publicaciones y solicitudes, y sus miembros quedaron sin equipo"
    }


@app.get("/equipos_traer/{id_equipo}", response_model=DatosTeams)
async def obtener_equipo(id_equipo: int, db: Session = Depends(get_db)):
    equipo = db.query(Equipos).filter(Equipos.Id_team == id_equipo).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")
    return equipo


@app.put("/equipos/actualizar/{id_equipo}")
async def actualizar_equipo(
    id_equipo: int,
    nueva_descripcion: str = Form(None),
    nuevo_logo: UploadFile = File(None),
    nueva_location: str = Form(None),  # Nuevo parámetro para location
    nuevos_requisitos_join: str = Form(None), # Nuevo parámetro para requisitos_join
    db: Session = Depends(get_db) # Asegúrate de que 'get_db' esté definido
):
    equipo = db.query(Equipos).filter(Equipos.Id_team == id_equipo).first()

    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")

    # 1. Actualizar Descripción
    if nueva_descripcion:
        equipo.Descripcion = nueva_descripcion

    # 2. Actualizar Location (nuevo campo)
    if nueva_location:
        equipo.location = nueva_location

    # 3. Actualizar Requisitos de Ingreso (nuevo campo)
    if nuevos_requisitos_join:
        equipo.requisitos_join = nuevos_requisitos_join

    # 4. Actualizar Logo (Mantenemos tu lógica existente)
    if nuevo_logo:
        # Guardar el nuevo logo
        # Se recomienda generar un nombre de archivo único para evitar colisiones
        # Pero mantendremos tu lógica de nombre de archivo por ahora
        file_location = f"logosteams/{nuevo_logo.filename}"
        os.makedirs("logosteams", exist_ok=True)
        # Es crucial usar 'await nuevo_logo.read()' dentro de una función async
        with open(file_location, "wb") as buffer:
            # Leer el archivo por chunks es más seguro para archivos grandes
            content = await nuevo_logo.read()
            buffer.write(content)

        equipo.logoTeam = file_location

    db.commit()
    db.refresh(equipo) # Opcional: recargar el objeto para asegurar que los datos son los más recientes
    return {"mensaje": "Equipo actualizado correctamente", "equipo_actualizado": equipo}

@app.put("/usuario/actualizar-celular")
async def actualizar_celular(
    correo: str = Query(...),
    celular: str = Form(...),
    db: Session = Depends(get_db)
):
    # Buscar el usuario por correo
    usuario = db.query(Registro).filter(Registro.correo == correo).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Verificar si el nuevo celular es el mismo que el actual
    if usuario.celular == celular:
        raise HTTPException(
            status_code=400,
            detail=f"Ya tienes registrado ese número: {celular}, prueba con otro número."
        )

    # Actualizar el número de celular
    usuario.celular = celular
    db.commit()
    db.refresh(usuario)

    return {"message": "Número de celular actualizado", "celular": usuario.celular}

@app.put("/usuario/actualizar-nombre")
async def actualizar_nombre(
    correo: str = Query(...),
    nombre: str = Form(...),
    db: Session = Depends(get_db)
):
    # Buscar el usuario por correo
    usuario = db.query(Registro).filter(Registro.correo == correo).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Verificar si el nuevo nombre es el mismo que el actual
    if usuario.nombre == nombre:
        raise HTTPException(
            status_code=400,
            detail=f"Ya te llamas {nombre}, prueba con otro nombre."
        )

    # Actualizar el nombre del usuario
    usuario.nombre = nombre
    db.commit()
    db.refresh(usuario)

    return {"message": "Nombre actualizado", "nombre": usuario.nombre}

from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
import random
import smtplib  # Aquí puedes usar cualquier sistema de correos (esto es ejemplo básico)


# Esta es la estructura temporal que guardará el código de verificación.
codigo_verificacion = {}

## Endpoint Para Actualizar la ciudad sin ID en la URL
@app.put("/usuario/actualizar-ciudad")
async def actualizar_ciudad(
    correo: str = Query(...),
    ciudad: str = Form(...),
    db: Session = Depends(get_db)
):
    # Buscar el usuario por correo
    usuario = db.query(Registro).filter(Registro.correo == correo).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Verificar si la nueva ciudad es la misma que ya tiene
    if usuario.ciudad == ciudad:
        raise HTTPException(
            status_code=400,
            detail=f"Ya estás registrado en {ciudad}, prueba con otra ciudad."
        )

    # Actualizar la ciudad
    usuario.ciudad = ciudad
    db.commit()
    db.refresh(usuario)

    return {"message": "Ciudad actualizada", "ciudad": usuario.ciudad}

## Endpoint Para Actualizar la posicion
@app.put("/usuario/actualizar-posicion")
async def actualizar_posicion(
    correo: str = Query(...),
    posicion: str = Form(...),
    db: Session = Depends(get_db)
):
    usuario = db.query(Registro).filter(Registro.correo == correo).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Validar si la posición ya es la misma (ignorando espacios y mayúsculas)
    if usuario.posicion and usuario.posicion.strip().lower() == posicion.strip().lower():
        raise HTTPException(
            status_code=400,
            detail="Ya tienes esa misma posición registrada. Intenta con otra."
        )

    usuario.posicion = posicion
    db.commit()
    db.refresh(usuario)

    return {"message": "Posición actualizada", "posicion": usuario.posicion}


@app.post("/confirmar_contraseña")
async def confirmar_contraseña(
    datos: ConfirmarContraseñaRequest,
    db: Session = Depends(get_db)
):
    usuario = db.query(Registro).filter(Registro.documento == datos.documento).first()

    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Verificar que la contraseña actual sea correcta
    if not bcrypt.checkpw(datos.contraseña_actual.encode('utf-8'), usuario.contraseña.encode('utf-8')):
        raise HTTPException(status_code=400, detail="Contraseña actual incorrecta")

    return {"mensaje": "Contraseña actual confirmada correctamente. Puedes proceder a actualizarla."}
@app.put("/torneos/cancelar/{id_torneo}")
async def cancelar_torneo(id_torneo: int, db: Session = Depends(get_db)):
    """
    Cambia el estado de un torneo a 'cancelado'.
    """
    torneo = db.query(Torneo).filter(Torneo.id_torneo == id_torneo).first()
    
    if not torneo:
        raise HTTPException(status_code=404, detail="Torneo no encontrado")
    
    if torneo.estado == "cancelado":
        return {"mensaje": "El torneo ya está cancelado."}
    
    torneo.estado = "cancelado"
    db.commit()
    db.refresh(torneo)
    
    return {"mensaje": f"El torneo con ID {id_torneo} ha sido cancelado exitosamente."}
# ---
## Segundo endpoint: Actualizar la contraseña (una vez confirmada la anterior)
@app.put("/actualizar_contraseña_nueva")
async def actualizar_contraseña_nueva(
    datos: ActualizarContraseñaNuevaRequest,
    db: Session = Depends(get_db)
):
    usuario = db.query(Registro).filter(Registro.documento == datos.documento).first()

    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Encriptar la nueva contraseña
    nueva_contraseña_encriptada = bcrypt.hashpw(datos.contraseña_nueva.encode('utf-8'), bcrypt.gensalt())

    # Guardar la nueva contraseña
    usuario.contraseña = nueva_contraseña_encriptada.decode('utf-8')

    db.commit()

    return {"mensaje": "Contraseña actualizada exitosamente."}


@app.post("/salir")
async def cerrar_sesion(response: Response):
    # Eliminamos la cookie 'access_token'
    response.delete_cookie(
        key="access_token",
        httponly=True,
        samesite="lax",
        secure=False  
    )
    return {"detail": "Sesión cerrada correctamente"}

## Endpoint Para Actualizar la descripción sin ID en la URL
@app.put("/usuario/actualizar-descripcion")
async def actualizar_descripcion(
    correo: str = Query(...),
    descripcion: str = Form(...),
    db: Session = Depends(get_db)
):
    usuario = db.query(Registro).filter(Registro.correo == correo).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Validar si ya tiene esa descripción (ignorando mayúsculas y espacios)
    if usuario.descripcion and usuario.descripcion.strip().lower() == descripcion.strip().lower():
        raise HTTPException(
            status_code=400,
            detail=f"Ya tienes esa misma descripción, prueba con otra."
        )

    usuario.descripcion = descripcion
    db.commit()
    db.refresh(usuario)
    return {"message": "Descripción actualizada", "descripcion": usuario.descripcion}


# Configurar logs para ver errores en la consola
logging.basicConfig(level=logging.INFO)
from fastapi import APIRouter

router = APIRouter()


## Endpoint Para Subir Video
@app.post("/subirvideo", response_model=dict)
async def subir_video(
    correo: str = Form(...),
    video: UploadFile = File(...),
    descripcion: str = Form(...),  
    db: Session = Depends(get_db),
):
    if video.content_type not in ["video/mp3", "video/mp4", "video/mkv", "video/avi", "video/mov", "video/webm"]:
        raise HTTPException(status_code=400, detail="Formato de video no soportado")

    usuario = db.query(Registro).filter(Registro.correo == correo).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    video_location = f"videos/{video.filename}"
    os.makedirs("videos", exist_ok=True)
    with open(video_location, "wb") as buffer:
        buffer.write(await video.read())

    ruta_video = f"videos/{video.filename}"
    nuevo_video = UserVideos(
        url=ruta_video,
        descripcion=descripcion,  # Guardar la descripción
        usuario_documento=usuario.documento
    )

    db.add(nuevo_video)
    db.commit()
    db.refresh(nuevo_video)

    return {"mensaje": "Video subido correctamente", "ruta": ruta_video}



@app.get("/id_equipo/{documento}")
def obtener_equipo_por_documento(documento: int, db: Session = Depends(get_db)):
    # Buscar al usuario en la base de datos por su documento
    usuario = db.query(Registro).filter(Registro.documento == documento).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    # Buscar el equipo donde el usuario es capitán
    equipo = db.query(Equipos).filter(Equipos.capitan_documento == usuario.documento).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="El usuario no lidera ningún equipo")
    
    return {"Id_team": equipo.Id_team}
## Endpoint Para Crear los Equipos
@app.post("/Teams")
async def registrar_cliente(
    nombreteam: str = Form(...),
    Descripcion: str = Form(...),
    # 🔥 CAMBIO 1: Eliminado 'numeropeople: int = Form(...)' 🔥
    documento_cap: str = Form(...), 
    capitanteam: str = Form(...),
    requisitos_join: str = Form(...),
    location: str = Form(...),
    logoteam: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Paso 1: Verificar si el capitán (por su documento) ya tiene un equipo
    existing_team = db.query(Equipos).filter(Equipos.capitan_documento == documento_cap).first()
    if existing_team:
        raise HTTPException(
            status_code=409, 
            detail="Este capitán ya tiene un equipo registrado."
        )

    # Paso 2: Verificar si el capitán existe en la tabla de usuarios
    capitan = db.query(Registro).filter(Registro.documento == documento_cap).first()
    if not capitan:
        raise HTTPException(status_code=404, detail="Capitán no encontrado en la base de datos")

    # Paso 3: Guardar el logo del equipo
    file_location = f"logosteams/{logoteam.filename}"
    os.makedirs("logosteams", exist_ok=True)
    with open(file_location, "wb") as buffer:
        buffer.write(await logoteam.read())
    ruta_Imagen = f"logosteams/{logoteam.filename}"
    
    # Paso 4: Crear la nueva instancia de equipo y añadirla a la sesión
    nuevo_Team = Equipos(
        nombreteam=nombreteam,
        Descripcion=Descripcion,
        numeropeople=1,  # 🔥 CAMBIO 2: Valor inicial fijo a 1 🔥
        capitanteam=capitanteam,
        requisitos_join=requisitos_join,
        location=location,
        logoTeam=ruta_Imagen,
        capitan_documento=capitan.documento,
    )
    db.add(nuevo_Team)
    
    # Paso 5: Confirmar la transacción
    try:
        db.commit()
        db.refresh(nuevo_Team)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al guardar en la base de datos: {e}")

    # Paso 6: Actualizar el usuario para vincularlo al equipo
    capitan.equipo_tiene = nuevo_Team.Id_team

    # Paso 7: Eliminar solicitudes de ingreso
    db.query(SolicitudesIngreso).filter(
        SolicitudesIngreso.documento_usuario == capitan.documento,
        SolicitudesIngreso.estado != "rechazada"
    ).delete(synchronize_session=False)

    # Paso 8: Confirmar los cambios finales
    db.commit()

    return nuevo_Team
#-------------------------------------partido----------------------------------------------------------------
@app.post("/crearPartido")
async def crear_partido(
    name: str = Form(...),
    hora: str = Form(...),
    dia: str = Form(...),
    apuesta: float = Form(...),
    ubicacionpartido: str = Form(...),
    tipo_futbol: str = Form(...),
    equipo_local: str = Form(...),
    Documento_Creador_P: str = Form(...),
    reglas: Optional[str] = Form(None),
    como_llegar: Optional[str] = Form(None),
    lugar: Optional[str] = Form(None),  # ✅ NUEVO CAMPO ACEPTADO
    logomatch: Optional[UploadFile] = File(None),
    imagen_cancha: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    try:
        # Guardar logo del partido si se envió
        logomatch_path = None
        if logomatch:
            os.makedirs("logospartidos", exist_ok=True)
            logomatch_path = f"logospartidos/{logomatch.filename}"
            with open(logomatch_path, "wb") as buffer:
                shutil.copyfileobj(logomatch.file, buffer)

        # Guardar imagen de cancha si se envió
        imagen_cancha_path = None
        if imagen_cancha:
            os.makedirs("imagenescancha", exist_ok=True)
            imagen_cancha_path = f"imagenescancha/{imagen_cancha.filename}"
            with open(imagen_cancha_path, "wb") as buffer:
                shutil.copyfileobj(imagen_cancha.file, buffer)

        # Crear el partido
        nuevo_partido = partidos(
            name=name,
            hora=hora,
            dia=dia,
            apuesta=apuesta,
            ubicacionpartido=ubicacionpartido,
            tipo_futbol=tipo_futbol,
            equipo_local=equipo_local,
            equipo_visitante=None,  # Aún no se ha aceptado el visitante
            estado_partido="en_proceso",
            ganador=None,
            Documento_Creador_P=Documento_Creador_P,
            logomatch=logomatch_path,
            imagen_cancha=imagen_cancha_path,
            reglas=reglas,
            como_llegar=como_llegar,
            goles_local=0,  # Inicializar goles
            goles_visitantes=0,  # Inicializar goles
            lugar=lugar  # ✅ NUEVO CAMPO GUARDADO
        )

        db.add(nuevo_partido)
        db.commit()
        db.refresh(nuevo_partido)

        return {
            "mensaje": "Partido creado exitosamente",
            "id_partido": nuevo_partido.id_Partido
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al crear partido: {str(e)}")
<<<<<<< HEAD
MAX_LIMIT = 20
@app.get("/partidos_finalizados", response_model=PartidosPaginadosResponse)
async def partidos_finalizados(
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0, description="Número de registros a saltar (offset)"),
    limit: int = Query(MAX_LIMIT, ge=1, le=MAX_LIMIT, description="Máximo número de registros a devolver (limit)")
):
    """
    Obtiene un conjunto paginado de partidos finalizados para scroll infinito.
    """
    # **1. Consulta Paginada**
    # Consulta (limit + 1) para saber si hay más resultados después del límite.
    partidos_db_query = db.query(PartidosModel).filter(
        PartidosModel.estado_partido == "finalizado"
    ).order_by(desc(PartidosModel.dia))
=======
    
    
@app.get("/partidos_finalizados")
async def partidos_finalizados(db: Session = Depends(get_db)):
    # Cambiar 'partidos' a un nombre diferente para evitar el conflicto
    partidos_lista = db.query(PartidosModel).filter(PartidosModel.estado_partido == "finalizado").all()
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e

    partidos_paginados = partidos_db_query.offset(skip).limit(limit + 1).all()

    # **2. Determinar si hay más páginas**
    tiene_mas = len(partidos_paginados) > limit
    
    # Si hay más, eliminamos el último elemento que solo usamos para la comprobación
    if tiene_mas:
        partidos_finalizados_db = partidos_paginados[:-1]
    else:
        partidos_finalizados_db = partidos_paginados

    if not partidos_finalizados_db and skip == 0:
        raise HTTPException(status_code=404, detail="No hay partidos finalizados.")
    
    # Si no hay resultados en la página solicitada (aunque skip sea > 0)
    if not partidos_finalizados_db and skip > 0:
        # Podrías devolver una lista vacía y tiene_mas=False, o un 200 con mensaje si prefieres
        # Pero seguiremos con el flujo de datos.
        return PartidosPaginadosResponse(partidos=[], tiene_mas=False)

    # El resto del código de procesamiento (pasos 2, 3, 4 y 5) es **el mismo**
    # pero ahora se ejecuta solo para los `partidos_finalizados_db` paginados.
    
    # 2. Recopilar IDs de equipos y documentos de creadores de manera eficiente
    # ... (tu lógica existente)
    ids_equipos = set()
    documentos_creadores = set()
    for partido in partidos_finalizados_db:
        # ... (código para recolectar IDs)
        if partido.equipo_local and partido.equipo_local.isdigit():
            ids_equipos.add(int(partido.equipo_local))
        if partido.equipo_visitante and partido.equipo_visitante.isdigit():
            ids_equipos.add(int(partido.equipo_visitante))
        documentos_creadores.add(partido.Documento_Creador_P)

    # 3. Realizar consultas masivas a la base de datos
    # ... (tu lógica existente)
    equipos_db = db.query(Equipos).filter(Equipos.Id_team.in_(ids_equipos)).all()
    creadores_db = db.query(Registro).filter(Registro.documento.in_(documentos_creadores)).all()

    # 4. Crear diccionarios de búsqueda rápida
    # ... (tu lógica existente)
    equipos_map = {str(equipo.Id_team): {"id": equipo.Id_team, "nombre": equipo.nombreteam, "logo": equipo.logoTeam} for equipo in equipos_db}
    creadores_map = {creador.documento: {"documento": creador.documento, "nombre": creador.nombre, "logo": creador.imagen} for creador in creadores_db}

    # 5. Construir la respuesta final (solo para los partidos paginados)
    partidos_data = []
    for partido in partidos_finalizados_db:
        # ... (tu lógica existente para construir `partido_info`)
        local_data = equipos_map.get(partido.equipo_local, {"id": None, "nombre": partido.equipo_local, "logo": None})
        visitante_data = equipos_map.get(partido.equipo_visitante, {"id": None, "nombre": partido.equipo_visitante, "logo": None})
        creador_data = creadores_map.get(partido.Documento_Creador_P, {"documento": partido.Documento_Creador_P, "nombre": "Desconocido", "logo": None})

        resultado_partido_str = ""
        if partido.goles_local > partido.goles_visitantes:
            resultado_partido_str = f"Ganador: {local_data['nombre']}"
        elif partido.goles_visitantes > partido.goles_local:
            resultado_partido_str = f"Ganador: {visitante_data['nombre']}"
        else:
            resultado_partido_str = "Empate"

        partido_info = {
            "id_partido": partido.id_Partido,
            "nombre_partido": partido.name,
            "dia": partido.dia,
            "logomatch": partido.logomatch,
            "resultado_partido": {
                "equipo_local": local_data,
                "equipo_visitante": visitante_data,
                "goles_local": partido.goles_local,
                "goles_visitantes": partido.goles_visitantes,
                "resultado": resultado_partido_str
            },
            "creador": creador_data
        }
        partidos_data.append(partido_info)

    # **6. Devolver la respuesta paginada**
    return PartidosPaginadosResponse(
        partidos=partidos_data, 
        tiene_mas=tiene_mas
    )

@app.get("/listar_partidos_filtrados/{documento}/{equipo_local}")
async def listar_partidos_filtrados(documento: str, equipo_local: str, db: Session = Depends(get_db)):
    partidos_filtrados = (
        db.query(
            partidos,
            Registro.imagen.label("logo_creador"),
            Registro.nombre.label("nombre_creador"),
            Registro.documento.label("documento_creador"),
            Equipos.Id_team.label("id_equipo"),
            Equipos.nombreteam.label("nombre_equipo"),
            Equipos.logoTeam.label("logo_equipo"),
        )
        .join(Registro, partidos.Documento_Creador_P == Registro.documento)
        .join(Equipos, partidos.equipo_local == Equipos.Id_team)
        .filter(
            partidos.Documento_Creador_P != documento,
            partidos.equipo_local != equipo_local,
            partidos.estado_partido == "en_proceso",
        )
        .all()
    )

    if not partidos_filtrados:
        raise HTTPException(status_code=404, detail="No hay partidos disponibles según los filtros aplicados.")

    resultado = []
    for partido, nombre_creador, logo_creador, documento_creador, id_equipo, nombre_equipo, logo_equipo in partidos_filtrados:
        # Verificar si el equipo ya envió solicitud pendiente (no importa el usuario)
        solicitud_pendiente = (
            db.query(SolicitudUnirse)
            .filter(
                SolicitudUnirse.id_partido == partido.id_Partido,
                SolicitudUnirse.id_equipo == equipo_local,
                SolicitudUnirse.estado == "pendiente"
            )
            .first()
        )

        resultado.append({
            **partido.__dict__,
            "lugar": partido.lugar,
            "id_partido": partido.id_Partido,
            "creador": {
                "documento": documento_creador,
                "nombre": nombre_creador,
                "logo": logo_creador,
            },
            "equipo_local": {
                "id": id_equipo,
                "nombre": nombre_equipo,
                "logo": logo_equipo,
            },
            "solicitud_enviada": bool(solicitud_pendiente)
        })
    
    return resultado
@app.post("/reportar_partido/", status_code=status.HTTP_201_CREATED)
def reportar_partido(reporte_data: schemas.ReportePartido, db: Session = Depends(get_db)):
    """
    Registers a party report in the database.
    """
    # Verify that the team exists
    equipo = db.query(modelo.Equipos).filter(modelo.Equipos.Id_team == reporte_data.id_equipo_reporta).first()
    usuario = db.query(modelo.Registro).filter(modelo.Registro.documento == reporte_data.documento_reporta).first()
    
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Create a new instance of the Reporte_Partido model
    db_reporte = modelo.Reporte_Partido(
        documento_reporta=reporte_data.documento_reporta,
        id_equipo_reporta=reporte_data.id_equipo_reporta,
        id_partido_reportado=reporte_data.id_partido_reportado, # ✨ Se agrega este campo
        motivo=reporte_data.motivo,
        fecha_reporte=datetime.utcnow()
    )

    try:
        db.add(db_reporte)
        db.commit()
        db.refresh(db_reporte)
        return {"message": "Reporte enviado exitosamente", "reporte_id": db_reporte.id_reporte}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al guardar el reporte: {str(e)}")
@app.get("/listarpartidos/{excluir_name}", response_model=List[Partidos])
async def listar_partidos(excluir_name: str, db: Session = Depends(get_db)):
    excluir_name = excluir_name.strip().lower()
    lista_Partidos = db.query(partidos).filter(func.lower(partidos.id_Partido) != excluir_name).all()

    if not lista_Partidos:
        raise HTTPException(status_code=404, detail="No hay partidos disponibles")
    return lista_Partidos

from modelo import partidos as PartidosModel  # ← O mejor: cambia el nombre del modelo a "Partidos"

@app.get("/partidos_finalizados/{documento}", response_model=List[Partidos])
async def partidos_finalizados(
    documento: str, 
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    resultados = db.query(PartidosModel).filter(
        PartidosModel.Documento_Creador_P == documento,
        PartidosModel.estado_partido == "finalizado"
    ).order_by(PartidosModel.id_Partido.desc()).offset(skip).limit(limit).all() # <-- Uso de offset y limit
    
    if not resultados and skip == 0:
        raise HTTPException(status_code=404, detail="No hay partidos finalizados para este usuario.")
    return resultados   

@app.get("/partidos_en_espera/{documento}", response_model=List[Partidos])
async def partidos_en_espera(
    documento: str, 
    skip: int = 0, # <-- Desplazamiento
    limit: int = 10, # <-- Límite por página (ej. 10 partidos)
    db: Session = Depends(get_db)
):
    """
    Recupera partidos en estado 'en_proceso' o 'en_juego' creados por el usuario,
    aplicando paginación.
    """
    
    # La paginación se aplica aquí
    resultados = db.query(PartidosModel).filter(
        PartidosModel.Documento_Creador_P == documento,
        PartidosModel.estado_partido.in_(["en_proceso", "en_juego"])
    ).order_by(PartidosModel.id_Partido.desc()).offset(skip).limit(limit).all()

    # ELIMINADO: La línea 'raise HTTPException(status_code=404, ...)'
    # Al quitarla, si no hay resultados, se retorna [] con código 200, 
    # lo cual es lo ideal para la paginación.
    
    return resultados

@app.get("/partido/{id_partido}")
async def obtener_partido_por_id(id_partido: int, db: Session = Depends(get_db)):
    partido_con_creador = (
        db.query(
            PartidosModel,
            Registro.nombre.label("nombre_creador"),
            Registro.imagen.label("imagen_creador"),
            Registro.documento.label("documento_creador")
        )
        .join(Registro, PartidosModel.Documento_Creador_P == Registro.documento)
        .filter(PartidosModel.id_Partido == id_partido)
        .first()
    )

    if not partido_con_creador:
        raise HTTPException(status_code=404, detail="Partido no encontrado.")

    partido, nombre_creador, imagen_creador, documento_creador = partido_con_creador

    return {
        "id_Partido": partido.id_Partido,
        "estado":partido.estado_partido,
        "name": partido.name,
        "hora": partido.hora,
        "dia": partido.dia,
        "lugar": partido.lugar,
        "apuesta": partido.apuesta,
        "ubicacionpartido": partido.ubicacionpartido,
        "logomatch": partido.logomatch,
        "imagen_cancha": partido.imagen_cancha,
        "tipo_futbol": partido.tipo_futbol,
        "equipo_local": partido.equipo_local,
        "equipo_visitante": partido.equipo_visitante,
        "estado_partido": partido.estado_partido,
        "ganador": partido.ganador,
        "reglas": partido.reglas,
        "como_llegar": partido.como_llegar,
        "goles_local": partido.goles_local,
        "goles_visitantes": partido.goles_visitantes,
        "creador": {
            "nombre": nombre_creador,
            "imagen": imagen_creador,
            "documento": documento_creador
        }
    }

@app.get("/partidos/activos/{id_equipo}", response_model=List[Partidos])
async def obtener_partidos_activos(
    id_equipo: str, 
    skip: int = 0,    # <-- Nuevo: Desde dónde empezar (offset)
    limit: int = 10,  # <-- Nuevo: Cuántos traer (limit por defecto 10)
    db: Session = Depends(get_db)
):
    """
    Obtiene partidos activos para un equipo específico con paginación usando app.get.
    """
    
    # 1. Base de la consulta
    base_query = db.query(partidos).options(
        joinedload(partidos.creador) 
    ).filter(
        or_(
            partidos.estado_partido == "en_proceso",
            partidos.estado_partido == "en_juego",
        ),
        or_(
            partidos.equipo_local == id_equipo,
            partidos.equipo_visitante == id_equipo
        )
    )

    # 2. Aplicar paginación (offset y limit)
    partidos_activos = base_query.offset(skip).limit(limit).all()

    # 3. Manejo de errores para la primera carga
    if not partidos_activos and skip == 0:
        # Solo lanza 404 si es la primera página (skip=0) y no hay resultados
        raise HTTPException(status_code=404, detail="No hay partidos activos para este equipo.")

    # 4. Devolver resultados
    return partidos_activos

@app.get("/partidos/final/{id_equipo}", response_model=List[Partidos])
async def obtener_partidos_final(id_equipo: str, db: Session = Depends(get_db)):
    partidos_activos = db.query(partidos).filter(
        or_(
            partidos.estado_partido == "finalizado",
        ),
        or_(
            partidos.equipo_local == id_equipo,
            partidos.equipo_visitante == id_equipo
        )
    ).all()

    if not partidos_activos:
        raise HTTPException(status_code=404, detail="No hay partidos activos para este equipo.")

    return partidos_activos
@app.post("/solicitar_unirse/")
async def solicitar_unirse(solicitud: SolicitudUnirseCreate, db: Session = Depends(get_db)):
    # Verificar si el partido existe
    partido = db.query(partidos).filter(partidos.id_Partido == solicitud.id_partido).first()
    if not partido:
        raise HTTPException(status_code=404, detail="Partido no encontrado")

    # Verificar si ya existe una solicitud pendiente para el mismo equipo en este partido
    solicitud_existente = db.query(SolicitudUnirse).filter(
        SolicitudUnirse.id_partido == solicitud.id_partido,
        SolicitudUnirse.id_equipo == solicitud.id_equipo,
        SolicitudUnirse.estado == 'pendiente'
    ).first()

    if solicitud_existente:
        raise HTTPException(status_code=400, detail="Solicitud ya enviada por algún miembro de tu equipo")

    # Crear la solicitud de unirse
    nueva_solicitud = SolicitudUnirse(
        id_usuario=solicitud.id_usuario,
        id_equipo=solicitud.id_equipo,
        id_partido=solicitud.id_partido,
        estado='pendiente'
    )

    db.add(nueva_solicitud)
    db.commit()
    db.refresh(nueva_solicitud)

    return {"mensaje": "Solicitud enviada con éxito", "id_solicitud": nueva_solicitud.id_solicitud}

def solicitar_unirse(id_partido: int, solicitud: SolicitudUnirseCreate, db: Session = Depends(get_db)):
    # Verificar si el partido existe
    partido = db.query(partidos).filter(partidos.id_Partido == id_partido).first()
    if not partido:
        raise HTTPException(status_code=404, detail="Partido no encontrado")

    # Crear la solicitud de unirse
    nueva_solicitud = SolicitudUnirse(
        id_usuario=solicitud.id_usuario,
        id_equipo=solicitud.id_equipo,
        id_partido=id_partido,
        estado='pendiente'
    )

    db.add(nueva_solicitud)
    db.commit()
    db.refresh(nueva_solicitud)

    return {"mensaje": "Solicitud enviada con éxito", "id_solicitud": nueva_solicitud.id_solicitud}
  # lista los torneos de un usuario


@app.post("/aceptar_solicitud/{id_solicitud}")
async def aceptar_solicitud(id_solicitud: int, db: Session = Depends(get_db)):
    # Buscar la solicitud
    solicitud = db.query(SolicitudUnirse).filter(SolicitudUnirse.id_solicitud == id_solicitud).first()
    if not solicitud:
        raise HTTPException(status_code=404, detail="Solicitud no encontrada")

    # Buscar el partido
    partido = db.query(partidos).filter(partidos.id_Partido == solicitud.id_partido).first()
    if not partido:
        raise HTTPException(status_code=404, detail="Partido no encontrado")

    # Actualizar el estado de la solicitud
    solicitud.estado = 'aceptada'
    partido.equipo_visitante = solicitud.id_equipo
    partido.estado_partido = 'en_Juego'

    db.commit()

    return {"mensaje": "Solicitud aceptada, partido en juego"}

@app.post("/rechazar_solicitud/{id}")
async def rechazar_solicitud(id: int, db: Session = Depends(get_db)):
    print(f"ID recibido para rechazar: {id}")

    # Buscar la solicitud en la tabla correcta
    solicitud = db.query(SolicitudesIngreso).filter(SolicitudesIngreso.id == id).first()
    print("Solicitud encontrada:", solicitud)

    if not solicitud:
        print("No se encontró la solicitud en la base de datos")
        raise HTTPException(status_code=404, detail="Solicitud no encontrada")

    # Actualizar el estado de la solicitud a rechazada
    solicitud.estado = 'rechazada'
    db.commit()
    print(f"Solicitud {id} rechazada correctamente.")

    return {"mensaje": "Solicitud rechazada correctamente"}


@app.get("/solicitudes_pendientesPartidos/{id_partido}")
async def solicitudes_pendientes(id_partido: int, db: Session = Depends(get_db)):
    # Buscar las solicitudes pendientes para un partido específico
    solicitudes = db.query(SolicitudUnirse).filter(SolicitudUnirse.id_partido == id_partido, SolicitudUnirse.estado == 'pendiente').all()
    
    if not solicitudes:
        raise HTTPException(status_code=404, detail="No hay solicitudes pendientes para este partido")

    return {"solicitudes_pendientes": solicitudes}

class GolesUpdate(BaseModel):
    goles_local: int
    goles_visitante: int


@app.post("/actualizar_goles/{id_partido}")
async def actualizar_goles(id_partido: int, goles: GolesUpdate, db: Session = Depends(get_db)):
    # Buscar el partido en la base de datos
    partido = db.query(partidos).filter(partidos.id_Partido == id_partido).first()
    if not partido:
        raise HTTPException(status_code=404, detail="Partido no encontrado")

    # Actualizar los goles
    partido.goles_local = goles.goles_local
    partido.goles_visitantes = goles.goles_visitante

    # Determinar el ganador
    if goles.goles_local > goles.goles_visitante:
        partido.ganador = partido.equipo_local
    elif goles.goles_local < goles.goles_visitante:
        partido.ganador = partido.equipo_visitante
    else:
        partido.ganador = "Empate"

    # Marcar el partido como finalizado
    partido.estado_partido = "finalizado"

    # Guardar los cambios en la base de datos
    db.commit()
    db.refresh(partido)

    return {"mensaje": "Goles actualizados y partido finalizado", "id_partido": id_partido}


@app.delete("/partidos/{id_partido}")
async def eliminar_partido(id_partido: int, db: Session = Depends(get_db)):
    """
    Elimina un partido existente por su ID, asegurando la eliminación de sus solicitudes asociadas.
    """
    partido_a_eliminar = db.query(partidos).filter(partidos.id_Partido == id_partido).first()

    if not partido_a_eliminar:
        raise HTTPException(status_code=404, detail="Partido no encontrado")

    # Paso crucial: Eliminar las solicitudes de unirse al partido relacionadas
    # Usamos .delete() directamente en la query para mayor eficiencia
    # synchronize_session=False es a menudo necesario cuando se elimina un conjunto de objetos sin cargarlos primero
    db.query(SolicitudUnirse).filter(SolicitudUnirse.id_partido == id_partido).delete(synchronize_session=False)

    # Ahora sí, elimina el partido
    db.delete(partido_a_eliminar)

    # Guarda los cambios en la base de datos
    db.commit()

    return {"se elimino tu partido correctamente"}

@app.post("/cancelar_partido/{id_partido}/{id_equipo}")
async def cancelar_partido(id_partido: int, id_equipo: int, db: Session = Depends(get_db)):
    partido = db.query(partidos).filter(partidos.id_Partido == id_partido).first()
    if not partido:
        raise HTTPException(status_code=404, detail="Partido no encontrado")

    equipo = db.query(Equipos).filter(Equipos.Id_team == id_equipo).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")

    try:
        equipo_local_id = int(partido.equipo_local)
        equipo_visitante_id = int(partido.equipo_visitante)
    except Exception:
        raise HTTPException(status_code=500, detail="Error al convertir IDs de equipos")

    equipo_local_obj = db.query(Equipos).filter(Equipos.Id_team == equipo_local_id).first()
    equipo_visitante_obj = db.query(Equipos).filter(Equipos.Id_team == equipo_visitante_id).first()

    if id_equipo not in [equipo_local_id, equipo_visitante_id]:
        raise HTTPException(
            status_code=400,
            detail={
                "error": "El equipo no pertenece a este partido",
                "equipos_participantes": {
                    "equipo_local": {
                        "nombre": equipo_local_obj.nombreteam if equipo_local_obj else None,
                        "id": equipo_local_id
                    },
                    "equipo_visitante": {
                        "nombre": equipo_visitante_obj.nombreteam if equipo_visitante_obj else None,
                        "id": equipo_visitante_id
                    }
                }
            }
        )

    if id_equipo == equipo_local_id:
        partido.goles_local = 0
        partido.goles_visitantes = 1
        ganador_obj = equipo_visitante_obj
    else:
        partido.goles_local = 1
        partido.goles_visitantes = 0
        ganador_obj = equipo_local_obj

    partido.ganador = ganador_obj.Id_team if ganador_obj else None
    partido.estado_partido = "finalizado"

    db.commit()
    db.refresh(partido)

    return {
        "mensaje": "Partido cancelado por inasistencia. El equipo contrario gana 1-0.",
        "ganador_id": partido.ganador,
        "id_partido": id_partido

}
@app.get("/resultado_detallado/{id_partido}")
async def resultado_detallado(id_partido: int, db: Session = Depends(get_db)):
    # Buscar el partido en la base de datos
    partido = db.query(partidos).filter(partidos.id_Partido == id_partido).first()
    if not partido:
        raise HTTPException(status_code=404, detail="Partido no encontrado")

    # Verificar si el partido ha finalizado
    if partido.estado_partido != "finalizado":
        raise HTTPException(status_code=400, detail="El partido aún no ha finalizado")

    # Obtener los equipos
    equipo_local = db.query(Equipos).filter(Equipos.Id_team == partido.equipo_local).first()
    equipo_visitante = db.query(Equipos).filter(Equipos.Id_team == partido.equipo_visitante).first()

    if not equipo_local or not equipo_visitante:
        raise HTTPException(status_code=404, detail="Uno o ambos equipos no encontrados")

    # Obtener los datos del creador
    creador = db.query(Registro).filter(Registro.documento == partido.Documento_Creador_P).first()
    if not creador:
        raise HTTPException(status_code=404, detail="Creador no encontrado")

    # Datos comunes
    common_data = {
        "nombre_partido": partido.name,
        "logo_partido": partido.logomatch,
        "id_partido": partido.id_Partido,
        "fecha": partido.dia,
        "creador": {
            "documento": creador.documento,
            "nombre": creador.nombre,
            "logo": creador.imagen,
        },
    }

    # Si fue empate
    if partido.ganador is None or partido.ganador == "Empate":
        return {
            **common_data,
            "resultado": "Empate",
            "equipos": [
                {
                    "id": equipo_local.Id_team,
                    "nombre": equipo_local.nombreteam,
                    "logo": equipo_local.logoTeam,
                    "goles": partido.goles_local,
                },
                {
                    "id": equipo_visitante.Id_team,
                    "nombre": equipo_visitante.nombreteam,
                    "logo": equipo_visitante.logoTeam,
                    "goles": partido.goles_visitantes,
                },
            ],
        }

    # Si hay un ganador
    if str(partido.ganador) == str(equipo_local.Id_team):
        datos_ganador = {
            "id": equipo_local.Id_team,
            "nombre": equipo_local.nombreteam,
            "logo": equipo_local.logoTeam,
            "goles": partido.goles_local,
        }
        datos_perdedor = {
            "id": equipo_visitante.Id_team,
            "nombre": equipo_visitante.nombreteam,
            "logo": equipo_visitante.logoTeam,
            "goles": partido.goles_visitantes,
        }
    elif str(partido.ganador) == str(equipo_visitante.Id_team):
        datos_ganador = {
            "id": equipo_visitante.Id_team,
            "nombre": equipo_visitante.nombreteam,
            "logo": equipo_visitante.logoTeam,
            "goles": partido.goles_visitantes,
        }
        datos_perdedor = {
            "id": equipo_local.Id_team,
            "nombre": equipo_local.nombreteam,
            "logo": equipo_local.logoTeam,
            "goles": partido.goles_local,
        }
    else:
        raise HTTPException(
            status_code=400, detail="Ganador no coincide con los equipos del partido"
        )

    return {
        **common_data,
        "ganador": datos_ganador,
        "perdedor": datos_perdedor,
    }

@app.post("/actualizar_puntos/{id_partido}")
async def actualizar_puntos(id_partido: int, db: Session = Depends(get_db)):
    # Buscar el partido en la base de datos
    partido = db.query(partidos).filter(partidos.id_Partido == id_partido).first()
    if not partido:
        raise HTTPException(status_code=404, detail="Partido no encontrado")

    if partido.estado_partido != "finalizado":
        raise HTTPException(status_code=400, detail="El partido aún no ha finalizado")

    # Obtener los equipos
    equipo_local = db.query(Equipos).filter(Equipos.Id_team == partido.equipo_local).first()
    equipo_visitante = db.query(Equipos).filter(Equipos.Id_team == partido.equipo_visitante).first()

    if not equipo_local or not equipo_visitante:
        raise HTTPException(status_code=404, detail="Uno o ambos equipos no encontrados")

    # Actualizar puntos según el resultado
    if partido.ganador == partido.equipo_local:
        equipo_local.puntos += 200
        equipo_visitante.puntos -= 100
        if equipo_visitante.puntos < 0:
            equipo_visitante.puntos = 0
    elif partido.ganador == partido.equipo_visitante:
        equipo_visitante.puntos += 200
        equipo_local.puntos -= 100
        if equipo_local.puntos < 0:
            equipo_local.puntos = 0
    else:  # Empate
        equipo_local.puntos += 50
        equipo_visitante.puntos += 50

    # Actualizar niveles según los puntos
    def actualizar_nivel(equipo):
        if equipo.puntos >= 5000:
            equipo.nivel = 4
        elif equipo.puntos >= 2000:
            equipo.nivel = 3
        elif equipo.puntos >= 500:
            equipo.nivel = 2
        else:
            equipo.nivel = 1

    actualizar_nivel(equipo_local)
    actualizar_nivel(equipo_visitante)

    # Guardar los cambios en la base de datos
    db.commit()
    db.refresh(equipo_local)
    db.refresh(equipo_visitante)

    return {
        "mensaje": "Puntos y niveles actualizados correctamente",
        "id_partido": id_partido,
        "equipos": {
            "local": {
                "nombre": equipo_local.nombreteam,
                "puntos": equipo_local.puntos,
                "nivel": equipo_local.nivel
            },
            "visitante": {
                "nombre": equipo_visitante.nombreteam,
                "puntos": equipo_visitante.puntos,
                "nivel": equipo_visitante.nivel
            }
        }
    }

#-------------------------------------TORNEO-----------------------------------------------------------------




router = APIRouter()


@app.post("/crearTorneo")
async def crear_torneo(
    nombre: str = Form(...),
    documento_creador: str = Form(...),
    tp_futbol: str = Form(...),
    tipo_torneo: str = Form(...),
    fecha_inicio: str = Form(...),
    ubicacion: str = Form(...),
    como_llegar: str = Form(...),
    lugar: str = Form(...),
    numero_participantes: int = Form(...),
    premiacion: str = Form(...),
    reglas: str = Form(...),
    categorias: str = Form(...),
    costo_inscripcion: float = Form(...),
    imagen_cancha: Optional[UploadFile] = File(None),
    torneo_logo: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    # Crear carpetas si no existen
    os.makedirs("imagenes", exist_ok=True)
    os.makedirs("logos", exist_ok=True)

    # Guardar archivos si vienen
    ruta_imagen_cancha = None
    if imagen_cancha:
        ruta_imagen_cancha = f"imagenes/{imagen_cancha.filename}"
        with open(ruta_imagen_cancha, "wb") as buffer:
            shutil.copyfileobj(imagen_cancha.file, buffer)

    ruta_logo_torneo = None
    if torneo_logo:
        ruta_logo_torneo = f"logos/{torneo_logo.filename}"
        with open(ruta_logo_torneo, "wb") as buffer:
            shutil.copyfileobj(torneo_logo.file, buffer)

    # Crear el torneo en la BD
    nuevo_torneo = Torneos(
        nombre=nombre,
        documento_creador=documento_creador,
        tipo_torneo=tipo_torneo,
        tp_futbol=tp_futbol,
        fecha_inicio=fecha_inicio,
        ubicacion=ubicacion,
        como_llegar=como_llegar,
        lugar=lugar,
        numero_participantes=numero_participantes,
        premiacion=premiacion,
        reglas=reglas,
        categorias=categorias,
        costo_inscripcion=costo_inscripcion,
        imagen_cancha=ruta_imagen_cancha,
        torneo_logo=ruta_logo_torneo,
        estado="en espera",
        id_ganador=None
    )

    db.add(nuevo_torneo)
    db.commit()
    db.refresh(nuevo_torneo)

    return {"mensaje": "Torneo creado exitosamente", "torneo": nuevo_torneo.id_torneo}

@app.get("/torneosDisponibles/{documento_usuario}")
async def obtener_torneos_disponibles(documento_usuario: str, db: Session = Depends(get_db)):
    # 1. Obtener el usuario para saber su equipo
    usuario = db.query(Registro).filter(Registro.documento == documento_usuario).first()
    if not usuario:
        return {"mensaje": "Usuario no encontrado."}

    equipo_id = usuario.equipo_tiene

    # 2. Obtener torneos que no sean del usuario y estén en estado "en espera"
    torneos = db.query(Torneos).filter(
        Torneos.documento_creador != documento_usuario,
        Torneos.estado == "en espera"
    ).all()

    if not torneos:
        return {"mensaje": "No se encontraron torneos disponibles."}

    torneos_con_info = []

    for torneo in torneos:
        creador = db.query(Registro).filter(Registro.documento == torneo.documento_creador).first()

        solicitud_existente = db.query(SolicitudesTorneo).filter(
            and_(
                SolicitudesTorneo.id_torneo == torneo.id_torneo,
                SolicitudesTorneo.id_equipo == str(equipo_id)
            )
        ).first()

        torneo_info = {
            "id_torneo": torneo.id_torneo,
            "nombre": torneo.nombre,
            "documento_creador": torneo.documento_creador,
            "tp_futbol": torneo.tp_futbol,
            "tipo_torneo": torneo.tipo_torneo,
            "fecha_inicio": torneo.fecha_inicio,
            "ubicacion": torneo.ubicacion,
            "como_llegar": torneo.como_llegar,
            "lugar": torneo.lugar,
            "imagen_cancha": torneo.imagen_cancha,
            "numero_participantes": torneo.numero_participantes,
            "premiacion": torneo.premiacion,
            "reglas": torneo.reglas,
            "categorias": torneo.categorias,
            "costo_inscripcion": torneo.costo_inscripcion,
            "torneo_logo": torneo.torneo_logo,
            "estado": torneo.estado,
            "id_ganador": torneo.id_ganador,
            "creador": {
                "documento": creador.documento,
                "nombre": creador.nombre,
                "imagen": creador.imagen
            },
            "equipo_envio_solicitud": solicitud_existente is not None
        }

        torneos_con_info.append(torneo_info)

    return {
        "mensaje": "Torneos disponibles encontrados",
        "torneos": torneos_con_info
    }

@app.get("/torneos_info/{id_torneo}")
async def obtener_info_torneo(id_torneo: str, db: Session = Depends(get_db)):
    """
    Obtiene la información detallada de un torneo por su ID.
    """
    # 1. Obtener el torneo por su ID
    torneo = db.query(Torneos).filter(Torneos.id_torneo == id_torneo).first()
    
    # 2. Si el torneo no se encuentra, retornar un error 404
    if not torneo:
        raise HTTPException(status_code=404, detail="Torneo no encontrado.")
    
    # 3. Obtener la información del creador del torneo
    creador = db.query(Registro).filter(Registro.documento == torneo.documento_creador).first()
    
    # 4. Construir el objeto de respuesta
    torneo_info = {
        "id_torneo": torneo.id_torneo,
        "nombre": torneo.nombre,
        "documento_creador": torneo.documento_creador,
        "tp_futbol": torneo.tp_futbol,
        "tipo_torneo": torneo.tipo_torneo,
        "fecha_inicio": torneo.fecha_inicio,
        "ubicacion": torneo.ubicacion,
        "como_llegar": torneo.como_llegar,
        "lugar": torneo.lugar,
        "imagen_cancha": torneo.imagen_cancha,
        "numero_participantes": torneo.numero_participantes,
        "premiacion": torneo.premiacion,
        "reglas": torneo.reglas,
        "categorias": torneo.categorias,
        "costo_inscripcion": torneo.costo_inscripcion,
        "torneo_logo": torneo.torneo_logo,
        "estado": torneo.estado,
        "id_ganador": torneo.id_ganador,
        "creador": {
            "documento": creador.documento,
            "nombre": creador.nombre,
            "imagen": creador.imagen
        } if creador else None # Maneja el caso si el creador no se encuentra
    }
    
    return {
        "mensaje": "Información del torneo encontrada",
        "torneo": torneo_info
    }

@app.get("/torneos_informacion/{id_torneo}")
async def obtener_info_torneo(id_torneo: str, db: Session = Depends(get_db)):
    """
    Obtiene la información detallada de un torneo por su ID.
    """
    # 1. Obtener el torneo por su ID
    torneo = db.query(Torneos).filter(Torneos.id_torneo == id_torneo).first()
    
    # 2. Si el torneo no se encuentra, retornar un error 404
    if not torneo:
        raise HTTPException(status_code=404, detail="Torneo no encontrado.")
    
    # 3. Obtener la información del creador del torneo
    creador = db.query(Registro).filter(Registro.documento == torneo.documento_creador).first()
    
    # 4. Construir el objeto de respuesta
    torneo_info = {
        "id_torneo": torneo.id_torneo,
        "nombre": torneo.nombre,
        "documento_creador": torneo.documento_creador,
        "tp_futbol": torneo.tp_futbol,
        "tipo_torneo": torneo.tipo_torneo,
        "fecha_inicio": torneo.fecha_inicio,
        "ubicacion": torneo.ubicacion,
        "como_llegar": torneo.como_llegar,
        "lugar": torneo.lugar,
        "imagen_cancha": torneo.imagen_cancha,
        "numero_participantes": torneo.numero_participantes,
        "premiacion": torneo.premiacion,
        "reglas": torneo.reglas,
        "categorias": torneo.categorias,
        "costo_inscripcion": torneo.costo_inscripcion,
        "torneo_logo": torneo.torneo_logo,
        "estado": torneo.estado,
        "id_ganador": torneo.id_ganador,
        "creador": {
            "documento": creador.documento,
            "nombre": creador.nombre,
            "imagen": creador.imagen
        } if creador else None # Maneja el caso si el creador no se encuentra
    }
    
    return {
        "mensaje": "Información del torneo encontrada",
        "torneo": torneo_info
    }

@app.get("/torneo/{id_torneo}/estado_equipo/{documento_usuario}", response_model=StatusTorneoResponse)
def get_estado_equipo_torneo(id_torneo: int, documento_usuario: str, db: Session = Depends(get_db)):
    # 1. Buscar al usuario y su equipo
    usuario = db.query(Registro).filter(Registro.documento == documento_usuario).first()
    if not usuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")

    id_equipo = usuario.equipo_tiene
    
    # 2. Verificar si el usuario es el creador del torneo
    torneo = db.query(Torneos).filter(Torneos.id_torneo == id_torneo).first()
    if not torneo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Torneo no encontrado")

    if torneo.documento_creador == documento_usuario:
        # Si el usuario es el creador, no importa si tiene un equipo
        # o si su equipo está en el torneo, tiene acceso total.
        return StatusTorneoResponse(
            estado="creador",
            nombre_equipo=None,
            id_equipo=None,
            es_creador=True
        )

    # Si no es el creador, verificamos su equipo.
    if id_equipo == 0:
        # El usuario no tiene equipo, por lo tanto no puede tener acceso como miembro
        return StatusTorneoResponse(
            estado="no_miembro",
            nombre_equipo=None,
            id_equipo=None,
            es_creador=False
        )

    equipo = db.query(Equipos).filter(Equipos.Id_team == id_equipo).first()
    if not equipo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Equipo no encontrado")

    # 3. Verificar el estado de la solicitud del equipo del usuario
    solicitud = db.query(SolicitudesTorneo).filter(
        SolicitudesTorneo.id_torneo == id_torneo,
        SolicitudesTorneo.id_equipo == str(id_equipo)
    ).first()

    if solicitud:
        return StatusTorneoResponse(
            estado=solicitud.estado,
            nombre_equipo=equipo.nombreteam,
            id_equipo=equipo.Id_team,
            es_creador=False
        )
    else:
        # El equipo no ha enviado solicitud para este torneo
        return StatusTorneoResponse(
            estado="no_miembro",
            nombre_equipo=equipo.nombreteam,
            id_equipo=equipo.Id_team,
            es_creador=False
        )
@app.get("/torneosFinalizados/{documento_creador}")
async def obtener_torneos_finalizados(documento_creador: str, db: Session = Depends(get_db)):
    # Filtrar los torneos por el documento del creador y estado 'finalizado'
    torneos = db.query(Torneos).filter( 
        Torneos.documento_creador == documento_creador, 
        Torneos.estado == "terminado"
    ).all()

    if not torneos:
        return {"mensaje": "No se encontraron torneos finalizados para este creador."}

    return {"mensaje": "Torneos finalizados encontrados", "torneos": torneos}

@app.get("/torneosEnJuego/{documento_creador}")
async def obtener_torneos_en_estado(documento_creador: str, db: Session = Depends(get_db)):
    # Filtrar los torneos por el documento del creador y los estados 'en espera' o 'en juego'
    torneos = db.query(Torneos).filter(
        Torneos.documento_creador == documento_creador, 
        Torneos.estado.in_(['en espera', 'en juego'])  # <-- ambos con espacio
    ).all()

    if not torneos:
        return {"mensaje": "No se encontraron torneos en espera o en sorteo para este creador."}

    return {"mensaje": "Torneos en espera o en sorteo encontrados", "torneos": torneos}
@app.get("/torneos_por_equipo/{id_equipo}")
async def obtener_torneos_por_equipo(id_equipo: str, db: Session = Depends(get_db)):
    torneos = (
        db.query(Torneos, Registro)
        .join(SolicitudesTorneo, Torneos.id_torneo == SolicitudesTorneo.id_torneo)
        .join(Registro, Registro.documento == Torneos.documento_creador)
        .filter(
            SolicitudesTorneo.id_equipo == id_equipo,
            SolicitudesTorneo.estado.in_(["aceptado", "eliminado", "retirado"]),
            Torneos.estado.in_(["en espera", "en juego"])
        )
        .all()
    )

    if not torneos:
        raise HTTPException(status_code=404, detail="No se encontraron torneos para este equipo")

    resultado = []
    for torneo, creador in torneos:
        torneo_dict = torneo.__dict__.copy()
        torneo_dict["documento_creador"] = creador.documento
        torneo_dict["nombre_creador"] = creador.nombre
        torneo_dict["logo_creador"] = creador.imagen
        resultado.append(torneo_dict)

    return {
        "mensaje": "Torneos encontrados para el equipo",
        "torneos": resultado
    }
        

# endpoint para actualizar el estado de los torneos 
@app.put("/actualizar_estado_torneo/{id_torneo}")
async def actualizar_estado_torneo(id_torneo: int, nuevo_estado: str, db: Session = Depends(get_db)):
    # Buscar el torneo por su ID
    torneo = db.query(Torneos).filter(Torneos.id_torneo == id_torneo).first()
    if not torneo:
        raise HTTPException(status_code=404, detail="Torneo no encontrado")

    # Actualizar el estado del torneo
    torneo.estado = nuevo_estado
    db.commit()
    db.refresh(torneo)

    return {"mensaje": "Estado del torneo actualizado", "nuevo_estado": torneo.estado}



#endpoint para obtener el estado de un torneo por su ID
@app.get("/estado_torneo/{id_torneo}")
async def obtener_estado_torneo(id_torneo: int, db: Session = Depends(get_db)):
    torneo = db.query(Torneos).filter(Torneos.id_torneo == id_torneo).first()
    if not torneo:
        raise HTTPException(status_code=404, detail="Torneo no encontrado")

    return {"estado": torneo.estado}

@app.get("/equiposensorteo/{id_equipo}")
async def obtener_equipos_en_sorteo(id_equipo: int, db: Session = Depends(get_db)):
    # Obtener los equipos con join hacia la tabla Equipo
    solicitudes = db.query(SolicitudesTorneo).filter(SolicitudesTorneo.id_equipo == id_equipo).all()

    if not solicitudes:
        raise HTTPException(status_code=404, detail="No se encontraron solicitudes para este equipo.")

    # Obtener el equipo con ese ID (puede que quieras traer más detalles)
    equipo = db.query(SolicitudesTorneo).filter(SolicitudesTorneo.id_equipo == id_equipo).first()

    if not equipo:
        raise HTTPException(status_code=404, detail="No se encontró el equipo con ese ID.")

    return {
        "mensaje": "Equipos encontrados",
        "equipo": equipo,
        "solicitudes": solicitudes
    }



#listar torneos con informacion de el creador y el torneo:
@app.get("/listar_torneos")
async def listar_torneos(db: Session = Depends(get_db)):
    torneos_con_creador = (
        db.query(
            Torneos,
            Registro.nombre.label("nombre_creador"),
            Registro.imagen.label("imagen_creador"),
            Registro.documento.label("documento_creador"),
        )
        .join(Registro, Torneos.documento_creador == Registro.documento)
        .all()
    )

    if not torneos_con_creador:
        raise HTTPException(status_code=404, detail="No hay torneos registrados.")

    return [
        {
            "id_torneo": torneo.id_torneo,
            "nombre": torneo.nombre,
            "documento_creador": torneo.documento_creador,
            "tipo_torneo": torneo.tipo_torneo,
            "tipo_futbol": torneo.tipo_futbol,
            "torneo_logo": torneo.torneo_logo,
            "numero_participantes": torneo.numero_participantes,
            "creador": {
                "nombre": nombre_creador,
                "imagen": imagen_creador,
                "documento": documento_creador,
                "torneo_logo": torneo.torneo_logo,
                "numero_participantes": torneo.numero_participantes,

            }
        }
        for torneo, nombre_creador, imagen_creador, documento_creador in torneos_con_creador
    ]
    
@app.get("/listar_torneo/{id_torneo}")
async def obtener_torneo_por_id(id_torneo: int, db: Session = Depends(get_db)):
    resultado = (
        db.query(
            Torneos,
            Registro.nombre.label("nombre_creador"),
            Registro.imagen.label("imagen_creador"),
            Registro.documento.label("documento_creador"),
        )
        .join(Registro, Torneos.documento_creador == Registro.documento)
        .filter(Torneos.id_torneo == id_torneo)
        .first()
    )

    if not resultado:
        raise HTTPException(status_code=404, detail="Torneo no encontrado.")

    torneo, nombre_creador, imagen_creador, documento_creador = resultado

    # Convertimos el objeto torneo a diccionario
    torneo_dict = {column.name: getattr(torneo, column.name) for column in torneo.__table__.columns}

    # Agregamos los datos del creador
    torneo_dict["creador"] = {
        "nombre": nombre_creador,
        "imagen": imagen_creador,
        "documento": documento_creador
    }

    return torneo_dict

@app.post("/enviarSolicitud/{id_torneo}")
def enviar_solicitud(id_torneo: int, id_equipo: str, db: Session = Depends(get_db)):
    try:
        # Verificar si ya existe una solicitud
        solicitud_existente = db.query(SolicitudesTorneo).filter_by(
            id_torneo=id_torneo,
            id_equipo=id_equipo
        ).first()

        if solicitud_existente:
            raise HTTPException(status_code=400, detail="Ya enviaste una solicitud a este torneo.")

        nueva_solicitud = SolicitudesTorneo(
            id_torneo=id_torneo,
            id_equipo=id_equipo,
            estado="pendiente"
        )

        db.add(nueva_solicitud)
        db.commit()
        db.refresh(nueva_solicitud)

        return {"mensaje": "Solicitud enviada exitosamente"}

    except Exception as e:
        print("Error:", e)
        raise HTTPException(status_code=500, detail="el equipo ya envio solicitud.")
    

@app.put("/gestionarSolicitud/{id_solicitud}")
async def gestionar_solicitud(id_solicitud: int, estado: str, db: Session = Depends(get_db)):
    if estado not in ["aceptado", "rechazado", "iniciar"]:
        raise HTTPException(status_code=400, detail="Estado inválido")
    solicitud = db.query(SolicitudesTorneo).filter(SolicitudesTorneo.id_solicitud == id_solicitud).first()
    if not solicitud and estado != "iniciar":
        raise HTTPException(status_code=404, detail="Solicitud no encontrada")

    # Solo el creador del torneo puede gestionar las solicitudes
    torneo = db.query(Torneos).filter(Torneos.id_torneo == (solicitud.id_torneo if solicitud else None)).first() if estado != "iniciar" else None

    if estado == "aceptado":
        solicitud.estado = "aceptado"
        num_aceptadas = len([s for s in torneo.solicitudes if s.estado == "aceptado"])
        if num_aceptadas >= 10: # Por ejemplo, si quieres 10 o más solicitudes aceptadas
            print("¡El torneo ya tiene 10 o más solicitudes aceptadas!")
        # Aquí podrías, por ejemplo, cerrar las admisiones
    elif estado == "rechazado":
        solicitud.estado = "rechazado"

    db.commit()
    db.refresh(solicitud)
    return {"mensaje": f"Solicitud {estado} con éxito", "solicitud": solicitud.id_solicitud}

@app.put("/torneos/{id_torneo}/estado")
async def actualizar_estado_torneo(id_torneo: int, nuevo_estado: str, db: Session = Depends(get_db)):
    # Definir los estados válidos para el torneo
    estados_validos_torneo = ["creado", "en juego", "finalizado", "cancelado", "abierto", "cerrado"] # Asegúrate de listar todos los estados que manejes

    if nuevo_estado not in estados_validos_torneo:
        raise HTTPException(status_code=400, detail=f"Estado de torneo inválido: '{nuevo_estado}'. Los estados válidos son: {', '.join(estados_validos_torneo)}")

    torneo = db.query(Torneos).filter(Torneos.id_torneo == id_torneo).first()

    if not torneo:
        raise HTTPException(status_code=404, detail="Torneo no encontrado.")

    # Validaciones específicas para cambiar a "en juego"
    if nuevo_estado == "en juego":
        # 1. Verificar el número de equipos aceptados
        equipos_aceptados_count = db.query(SolicitudesTorneo).filter(
            SolicitudesTorneo.id_torneo == id_torneo,
            SolicitudesTorneo.estado == "aceptado"
        ).count()
        min_participantes_para_iniciar = 3 # Puedes ajustar este valor o tomarlo de `torneo.min_participantes`

        if equipos_aceptados_count < min_participantes_para_iniciar:
            raise HTTPException(
                status_code=400,
                detail=f"No se puede iniciar el torneo. Se requieren al menos {min_participantes_para_iniciar} equipos aceptados, pero solo hay {equipos_aceptados_count}."
            )
        
        # 2. Asegurarse de que el torneo no esté ya en un estado final o en juego
        if torneo.estado in ["en juego", "finalizado", "cancelado"]:
            raise HTTPException(
                status_code=400,
                detail=f"El torneo ya está en estado '{torneo.estado}' y no puede ser iniciado."
            )
    torneo.estado = nuevo_estado
    db.commit()
    db.refresh(torneo)
    return {"mensaje": f"Estado del torneo actualizado a '{nuevo_estado}'", "id_torneo": torneo.id_torneo, "nuevo_estado": torneo.estado}

@app.get("/listartorneosi/{documento_creador}", response_model=List[Torneo])
async def listar_torneos(documento_creador: str, db: Session = Depends(get_db)):
    # Limpiar el documento del usuario a buscar
    documento_creador = documento_creador.strip()
    lista_Torneos = db.query(Torneos).filter(Torneos.Documento_Creador_Torneo == documento_creador).all() 
    if not lista_Torneos:
        raise HTTPException(status_code=404, detail="No hay Torneos disponibles para este creador")
    return lista_Torneos

@app.get("/solicitudes_pendientestorneo/{id_torneo}")
async def solicitudes_pendientestorneo(id_torneo: int, db: Session = Depends(get_db)):
    solicitudes = (
        db.query(SolicitudesTorneo, Equipos)
        .join(Equipos, SolicitudesTorneo.id_equipo == Equipos.Id_team)
        .filter(SolicitudesTorneo.id_torneo == id_torneo)
        .filter(SolicitudesTorneo.estado == "pendiente")
        .all()
    )

    if not solicitudes:
        return {"mensaje": "No hay solicitudes pendientes para este torneo."}

    resultado = []
    for solicitud, equipo in solicitudes:
        resultado.append({
            "id_solicitud": solicitud.id_solicitud,
            "id_equipo": equipo.Id_team,
            "nombre_equipo": equipo.nombreteam,
            "logo_equipo": equipo.logoTeam,
            "estado": solicitud.estado
        })

    return resultado

@app.get("/solicitudes_aceptadas/{id_torneo}")
async def solicitudes_aceptadas(id_torneo: int, db: Session = Depends(get_db)):
    solicitudes = (
        db.query(SolicitudesTorneo, Equipos)
        .join(Equipos, SolicitudesTorneo.id_equipo == Equipos.Id_team)
        .filter(SolicitudesTorneo.id_torneo == id_torneo)
        .filter(SolicitudesTorneo.estado == "aceptado")
        .all()
    )

    if not solicitudes:
        return {"mensaje": "No hay solicitudes aceptadas para este torneo."}

    resultado = []
    for solicitud, equipo in solicitudes:
        resultado.append({
            "id_solicitud": solicitud.id_solicitud,
            "id_equipo": equipo.Id_team,
            "nombre_equipo": equipo.nombreteam,
            "logo_equipo": equipo.logoTeam,
            "estado": solicitud.estado,
            "logoTeam": equipo.logoTeam,
            
        })

    return resultado

@app.get("/solicitudes_rechazadas/{id_torneo}")
async def solicitudes_rechazadas(id_torneo: int, db: Session = Depends(get_db)):
    solicitudes = (
        db.query(SolicitudesTorneo, Equipos)
        .join(Equipos, SolicitudesTorneo.id_equipo == Equipos.Id_team)
        .filter(SolicitudesTorneo.id_torneo == id_torneo)
        .filter(SolicitudesTorneo.estado == "rechazado")
        .all()
    )

    if not solicitudes:
        return {"mensaje": "No hay solicitudes rechazadas para este torneo."}

    resultado = []
    for solicitud, equipo in solicitudes:
        resultado.append({
            "id_solicitud": solicitud.id_solicitud,
            "id_equipo": equipo.Id_team,
            "nombre_equipo": equipo.nombreteam,
            "logo_equipo": equipo.logoTeam,
            "estado": solicitud.estado
        })

    return resultado


@app.get("/solicitudes_eliminadas/{id_torneo}")
async def solicitudes_eliminadas(id_torneo: int, db: Session = Depends(get_db)):
   
    # Consulta las solicitudes de torneo que están en estado "eliminado"
    # y únelas con la información del equipo.
    solicitudes = (
        db.query(SolicitudesTorneo, Equipos)
        .join(Equipos, SolicitudesTorneo.id_equipo == Equipos.Id_team)
        .filter(SolicitudesTorneo.id_torneo == id_torneo)
        .filter(SolicitudesTorneo.estado == "eliminado") # Filtra por el estado "eliminado"
        .all()
    )

    # Si no se encuentran solicitudes, devuelve un mensaje indicando que no hay.
    if not solicitudes:
        return {"mensaje": "No hay solicitudes eliminadas para este torneo."}

    # Formatea los resultados en una lista de diccionarios.
    resultado = []
    for solicitud, equipo in solicitudes:
        resultado.append({
            "id_solicitud": solicitud.id_solicitud,
            "id_equipo": equipo.Id_team,
            "nombre_equipo": equipo.nombreteam,
            "logo_equipo": equipo.logoTeam,
            "estado": solicitud.estado
        })

    return resultado


@app.put("/solicitud_torneo/eliminar/{id_torneo}/{id_equipo}")
async def eliminar_solicitud_torneo(id_torneo: int, id_equipo: int, db: Session = Depends(get_db)):
    # Busca la solicitud de torneo por id_torneo y id_equipo
    solicitud = (
        db.query(SolicitudesTorneo)
        .filter(SolicitudesTorneo.id_torneo == id_torneo)
        .filter(SolicitudesTorneo.id_equipo == id_equipo)
        .first()
    )

    # Si la solicitud no se encuentra, devuelve un error 404
    if not solicitud:
        raise HTTPException(
            status_code=404, detail="Solicitud de torneo no encontrada para el torneo y equipo especificados."
        )

    # Cambia el estado a "eliminado"
    solicitud.estado = "eliminado"

    # Guarda los cambios en la base de datos
    db.commit()
    # Refresca el objeto para obtener los datos actualizados de la base de datos
    db.refresh(solicitud)

    return {"mensaje": f"El estado de la solicitud para el torneo {id_torneo} y equipo {id_equipo} ha sido cambiado a 'eliminado'."}

@app.put("/solicitud_torneo/repichaje/{id_torneo}/{id_equipo}")
async def repichaje_solicitud_torneo(id_torneo: int, id_equipo: int, db: Session = Depends(get_db)):
   
    # Busca la solicitud de torneo por id_torneo y id_equipo
    solicitud = (
        db.query(SolicitudesTorneo)
        .filter(SolicitudesTorneo.id_torneo == id_torneo)
        .filter(SolicitudesTorneo.id_equipo == id_equipo)
        .first()
    )

    # Si la solicitud no se encuentra, devuelve un error 404
    if not solicitud:
        raise HTTPException(
            status_code=404, detail="Solicitud de torneo no encontrada para el torneo y equipo especificados."
        )

    # Cambia el estado a "aceptado"
    solicitud.estado = "aceptado"

    # Guarda los cambios en la base de datos
    db.commit()
    # Refresca el objeto para obtener los datos actualizados de la base de datos
    db.refresh(solicitud)

    return {"mensaje": f"El estado de la solicitud para el torneo {id_torneo} y equipo {id_equipo} ha sido cambiado a 'aceptado' (repichaje exitoso)."}


from sqlalchemy.exc import SQLAlchemyError
from schemas import EnfrentamientoCreate


@app.post("/agregar-enfrentamiento")
async def agregar_enfrentamiento(enfrentamiento: EnfrentamientoCreate, db: Session = Depends(get_db)):
    try:
        sql = text("""
            INSERT INTO Enfrentamientos (
                id_torneo, fecha, hora, equipo_a, equipo_b, resultado_a, resultado_b, ganador
            ) VALUES (
                :id_torneo, :fecha, :hora, :equipo_a, :equipo_b, :resultado_a, :resultado_b, :ganador
            );
        """)
        db.execute(sql, {
            "id_torneo": enfrentamiento.id_torneo,
            "fecha": enfrentamiento.fecha,
            "hora": enfrentamiento.hora,
            "equipo_a": enfrentamiento.equipo_a,
            "equipo_b": enfrentamiento.equipo_b,
            "resultado_a": enfrentamiento.resultado_a,
            "resultado_b": enfrentamiento.resultado_b,
            "ganador": enfrentamiento.ganador
        })
        db.commit()
        return {"mensaje": "Enfrentamiento agregado correctamente."}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
@app.get("/enfrentamientos_torneo/{id_torneo}", response_model=List[Dict[str, Any]])
async def obtener_enfrentamientos_torneo(id_torneo: int, db: Session = Depends(get_db)):
    enfrentamientos = (
        db.query(Enfrentamientos)
        .filter(
            Enfrentamientos.id_torneo == id_torneo,
            Enfrentamientos.estado == "En espera"
        )
        .all()
    )

    # Si no se encuentran enfrentamientos en espera para el torneo, devuelve un error 404
    if not enfrentamientos:
        raise HTTPException(
            status_code=404, detail=f"No se encontraron enfrentamientos 'En espera' para el torneo con ID {id_torneo}."
        )

    resultado = []
    for enfrentamiento in enfrentamientos:
        resultado.append({
            "id_enfrentamiento": enfrentamiento.id_enfrentamiento,
            "id_torneo": enfrentamiento.id_torneo,
            "fecha": enfrentamiento.fecha,
            "hora": enfrentamiento.hora,
            "equipo_a": enfrentamiento.equipo_a,
            "equipo_b": enfrentamiento.equipo_b,
            "resultado_a": enfrentamiento.resultado_a,
            "resultado_b": enfrentamiento.resultado_b,
            "ganador": enfrentamiento.ganador
        })

    return resultado
@app.get("/enfrentamientos/{id_enfrentamiento}/equipos")
async def obtener_equipos_enfrentamiento(id_enfrentamiento: int, db: Session = Depends(get_db)):
    enfrentamiento = (
        db.query(Enfrentamientos)
        .filter(Enfrentamientos.id_enfrentamiento == id_enfrentamiento)
        .first()
    )

    if not enfrentamiento:
        raise HTTPException(status_code=404, detail="Enfrentamiento no encontrado")

    def obtener_info_equipo(id_equipo: int):
        equipo = db.query(Equipos).filter(Equipos.Id_team == id_equipo).first()
        if not equipo:
            return None

        miembros = (
            db.query(Registro)
            .filter(Registro.equipo_tiene == id_equipo)
            .all()
        )

        miembros_info = [
            {
                "documento": miembro.documento,  # <-- Usar 'documento' en lugar de 'id'
                "nombre": miembro.nombre,
                "imagen": miembro.imagen     # <-- Usar 'imagen' en lugar de 'logo'
            }
            for miembro in miembros
        ]

        return {
            "id": equipo.Id_team,
            "nombre": equipo.nombreteam,
            "logo": equipo.logoTeam,
            "miembros": miembros_info
        }

    equipo_a_info = obtener_info_equipo(enfrentamiento.equipo_a)
    equipo_b_info = obtener_info_equipo(enfrentamiento.equipo_b)

    return {
        "equipo_a": equipo_a_info,
        "equipo_b": equipo_b_info
    }
@app.get("/enfrentamientos/{id_enfrentamiento}/creador_torneo")
async def get_creador_torneo_from_enfrentamiento(
    id_enfrentamiento: int, 
    db: Session = Depends(get_db)
):
    """
    Obtiene el documento del creador, el nombre y el ID del torneo al que pertenece un enfrentamiento.
    """
    enfrentamiento = db.query(Enfrentamientos).filter(
        Enfrentamientos.id_enfrentamiento == id_enfrentamiento
    ).first()
    
    if not enfrentamiento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Enfrentamiento no encontrado"
        )
        
    torneo = db.query(Torneos).filter(
        Torneos.id_torneo == enfrentamiento.id_torneo
    ).first()
    
    if not torneo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Torneo asociado no encontrado"
        )
    
    return {
        "creador_documento": torneo.documento_creador,
        "nombre_torneo": torneo.nombre,
        "id_torneo": torneo.id_torneo  # Agregamos el ID del torneo
    }
@app.get("/enfrentamientos/{id_enfrentamiento}/estado")
async def get_estado_enfrentamiento(
    id_enfrentamiento: int, 
    db: Session = Depends(get_db)
):
    """
    Obtiene el estado de un enfrentamiento específico.
    """
    enfrentamiento = db.query(Enfrentamientos).filter(
        Enfrentamientos.id_enfrentamiento == id_enfrentamiento
    ).first()
    
    if not enfrentamiento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Enfrentamiento no encontrado"
        )
    
    return {"estado": enfrentamiento.estado}
@app.delete("/enfrentamientos/{id_enfrentamiento}/cancelar")
async def cancelar_enfrentamiento(id_enfrentamiento: int, db: Session = Depends(get_db)):
  
    try:
        # Busca el enfrentamiento por su ID
        enfrentamiento = db.query(Enfrentamientos).filter(Enfrentamientos.id_enfrentamiento == id_enfrentamiento).first()

        # Si el enfrentamiento no se encuentra, devuelve un error 404
        if not enfrentamiento:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Enfrentamiento con ID {id_enfrentamiento} no encontrado."
            )

        # Elimina el enfrentamiento de la base de datos
        db.delete(enfrentamiento)
        db.commit() # Confirma la eliminación

        return {"mensaje": f"Enfrentamiento con ID {id_enfrentamiento} cancelado exitosamente."}

    except SQLAlchemyError as e:
        db.rollback() # Si hay un error, revierte la transacción
        # Al no especificar 'status_code', FastAPI por defecto usará 500 para errores internos
        raise HTTPException(
            detail=f"Error al cancelar el enfrentamiento: {str(e)}"
        )   
    
@app.get(
    "/equipos/{Id_team}",
    response_model=DatosTeams,
    status_code=status.HTTP_200_OK,
    summary="Obtener un equipo por ID",
    description="Recupera la información completa de un equipo, incluyendo su nombre y logo, por su ID."
)
def get_equipo_by_id(Id_team: int, db: Session = Depends(get_db)):
    """
    Obtiene la información de un equipo por su identificador único.

    - **Id_team**: El ID del equipo a buscar.
    """
    # Busca el equipo por su ID en la base de datos
    equipo = db.query(Equipos).filter(Equipos.Id_team == Id_team).first()
    
    # Si el equipo no se encuentra, levanta una excepción HTTP 404
    if not equipo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Equipo con ID {Id_team} no encontrado"
        )
    
    # Devuelve el equipo encontrado, FastAPI lo serializará con el esquema DatosTeams
    return equipo

@app.put("/torneos/{id_torneo}/finalizar")
async def finalizar_torneo(
    id_torneo: int,
    id_ganador: int,  # ID del equipo ganador
    db: Session = Depends(get_db)
):
    try:
        # Verifica si el torneo existe
        torneo = db.query(Torneos).filter(Torneos.id_torneo == id_torneo).first()
        if not torneo:
            raise HTTPException(status_code=404, detail=f"Torneo con ID {id_torneo} no encontrado.")

        # Actualiza el estado del torneo y asigna el ganador
        torneo.estado = "terminado"
        torneo.id_ganador = id_ganador

        # Actualiza los estados de los equipos en SolicitudesTorneo
        solicitudes = db.query(SolicitudesTorneo).filter(SolicitudesTorneo.id_torneo == id_torneo).all()
        for solicitud in solicitudes:
            if solicitud.id_equipo == str(id_ganador):  # id_equipo es String, así que comparamos como string
                solicitud.estado = "ganador"
            else:
                solicitud.estado = "eliminado"

        db.commit()
        db.refresh(torneo)

        return {
            "mensaje": f"Torneo '{torneo.nombre}' (ID: {id_torneo}) finalizado exitosamente.",
            "ganador_id": id_ganador,
            "equipos_actualizados": len(solicitudes)
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al finalizar el torneo: {str(e)}")



@app.get("/torneos/{id_torneo}/resultados_final", response_model=ResultadoTorneoCompletoResponse)
async def obtener_resultados_completos(id_torneo: int, db: Session = Depends(get_db)):
    # Obtener torneo
    torneo = db.query(Torneos).filter(Torneos.id_torneo == id_torneo).first()
    if not torneo:
        raise HTTPException(status_code=404, detail="Torneo no encontrado.")

    # Obtener creador del torneo
    creador = db.query(Registro).filter(Registro.documento == torneo.documento_creador).first()

    if not creador:
        raise HTTPException(status_code=404, detail="Creador del torneo no encontrado.")

    # Obtener equipo ganador
    ganador_solicitud = db.query(SolicitudesTorneo).filter(
        SolicitudesTorneo.id_torneo == id_torneo,
        SolicitudesTorneo.estado == "ganador"
    ).first()

    if not ganador_solicitud:
        raise HTTPException(status_code=404, detail="No se encontró equipo ganador para este torneo.")

    equipo_ganador = db.query(Equipos).filter(Equipos.Id_team == int(ganador_solicitud.id_equipo)).first()

    # Obtener perdedores
    perdedores_solicitudes = db.query(SolicitudesTorneo).filter(
        SolicitudesTorneo.id_torneo == id_torneo,
        SolicitudesTorneo.estado == "eliminado"
    ).all()

    equipos_perdedores = []
    for solicitud in perdedores_solicitudes:
        equipo = db.query(Equipos).filter(Equipos.Id_team == int(solicitud.id_equipo)).first()
        if equipo:
            equipos_perdedores.append(EquipoResponse(
                id=equipo.Id_team,
                nombre=equipo.nombreteam,
                logo=equipo.logoTeam
            ))

    return ResultadoTorneoCompletoResponse(
        torneo=TorneoResponse(
            id=torneo.id_torneo,
            nombre=torneo.nombre,
            tipo=torneo.tp_futbol,
            ubicacion=torneo.ubicacion,
            fecha_inicio=torneo.fecha_inicio,
            estado=torneo.estado,
            logo=torneo.torneo_logo,
            premiacion=torneo.premiacion,
            categorias=torneo.categorias,
            costo_inscripcion=torneo.costo_inscripcion,
            reglas=torneo.reglas,
            creador=CreadorResponse(
                documento=creador.documento,
                nombre=creador.nombre,
                imagen=creador.imagen
            )
        ),
        ganador=EquipoResponse(
            id=equipo_ganador.Id_team,
            nombre=equipo_ganador.nombreteam,
            logo=equipo_ganador.logoTeam
        ),
        perdedores=equipos_perdedores
    )
@app.get("/torneos/{id_torneo}/participantes", response_model=List[ParticipanteResponse])
async def obtener_participantes_torneo(id_torneo: int, db: Session = Depends(get_db)):
    # 1. Verificar si el torneo existe
    torneo = db.query(Torneos).filter(Torneos.id_torneo == id_torneo).first()
    if not torneo:
        raise HTTPException(status_code=404, detail="Torneo no encontrado.")

    # 2. Consultar todas las solicitudes del torneo
    # Usamos un join para obtener los datos del equipo y el estado de la solicitud en una sola consulta
    participantes = db.query(SolicitudesTorneo, Equipos).join(
        Equipos, SolicitudesTorneo.id_equipo == Equipos.Id_team
    ).filter(SolicitudesTorneo.id_torneo == id_torneo).all()

    # 3. Formatear la respuesta
    # Si no hay participantes, se retorna una lista vacía
    if not participantes:
        return []

    lista_participantes = []
    for solicitud, equipo in participantes:
        participante_data = ParticipanteResponse(
            id=equipo.Id_team,
            nombre=equipo.nombreteam,
            logo=equipo.logoTeam,
            estado=solicitud.estado
        )
        lista_participantes.append(participante_data)

    return lista_participantes


@app.get("/equipos/{id_equipo}/torneos", response_model=List[dict])
async def obtener_torneos_equipo_activos(id_equipo: str, db: Session = Depends(get_db)):
    try:
        # Buscar solicitudes aceptadas de este equipo
        solicitudes = db.query(SolicitudesTorneo).filter(
            SolicitudesTorneo.id_equipo == id_equipo,
            SolicitudesTorneo.estado == "aceptado"
        ).all()

        if not solicitudes:
            return []

        # Obtener los IDs de los torneos
        ids_torneos = [s.id_torneo for s in solicitudes]

        # Buscar torneos en estado "en espera" o "en juego"
        torneos = db.query(Torneos).filter(
            Torneos.id_torneo.in_(ids_torneos),
            Torneos.estado.in_(["en espera", "en juego"])
        ).all()

        # Convertir los torneos a diccionario, excluyendo atributos internos de SQLAlchemy
        resultado = []
        for t in torneos:
            torneo_dict = {
                "id_torneo": t.id_torneo,
                "nombre": t.nombre,
                "documento_creador": t.documento_creador,
                "tp_futbol": t.tp_futbol,
                "tipo_torneo": t.tipo_torneo,
                "fecha_inicio": t.fecha_inicio,
                "ubicacion": t.ubicacion,
                "como_llegar": t.como_llegar,
                "lugar": t.lugar,
                "imagen_cancha": t.imagen_cancha,
                "numero_participantes": t.numero_participantes,
                "premiacion": t.premiacion,
                "reglas": t.reglas,
                "categorias": t.categorias,
                "costo_inscripcion": t.costo_inscripcion,
                "torneo_logo": t.torneo_logo,
                "estado": t.estado,
                "id_ganador": t.id_ganador
            }
            resultado.append(torneo_dict)

        return resultado

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.put("/enfrentamientos/{id_enfrentamiento}/resultado")
async def registrar_resultado_enfrentamiento(
    id_enfrentamiento: int,
    # Aquí está el cambio: Espera un modelo Pydantic en el cuerpo de la solicitud
    resultado: ResultadoEnfrentamiento,
    db: Session = Depends(get_db)
):
    try:
        enfrentamiento = db.query(Enfrentamientos).filter(
            Enfrentamientos.id_enfrentamiento == id_enfrentamiento
        ).first()

        if not enfrentamiento:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Enfrentamiento con ID {id_enfrentamiento} no encontrado."
            )

        # Validar que ambos equipos pertenezcan al enfrentamiento
        # Acceder a los datos del objeto 'resultado'
        if {resultado.id_equipo_1, resultado.id_equipo_2} != {enfrentamiento.equipo_a, enfrentamiento.equipo_b}:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Los equipos proporcionados no coinciden con los del enfrentamiento."
            )

        # Asignar los goles al equipo A o B correctamente
        if resultado.id_equipo_1 == enfrentamiento.equipo_a:
            enfrentamiento.resultado_a = resultado.goles_equipo_1
            enfrentamiento.resultado_b = resultado.goles_equipo_2
        else:
            enfrentamiento.resultado_a = resultado.goles_equipo_2
            enfrentamiento.resultado_b = resultado.goles_equipo_1

        # Determinar ganador
        if enfrentamiento.resultado_a > enfrentamiento.resultado_b:
            enfrentamiento.ganador = str(enfrentamiento.equipo_a)
            enfrentamiento.estado = "Finalizado"
        elif enfrentamiento.resultado_b > enfrentamiento.resultado_a:
            enfrentamiento.ganador = str(enfrentamiento.equipo_b)
            enfrentamiento.estado = "Finalizado"
        else:
            enfrentamiento.estado = "Empate"
            enfrentamiento.ganador = None  # En empate, no hay ganador

        db.add(enfrentamiento)
        db.commit()
        db.refresh(enfrentamiento)

        enfrentamiento_data = {
            "id_enfrentamiento": enfrentamiento.id_enfrentamiento,
            "equipo_a": enfrentamiento.equipo_a,
            "resultado_a": enfrentamiento.resultado_a,
            "equipo_b": enfrentamiento.equipo_b,
            "resultado_b": enfrentamiento.resultado_b,
            "estado": enfrentamiento.estado
        }

        if enfrentamiento.estado == "Finalizado":
            enfrentamiento_data["ganador"] = enfrentamiento.ganador

        return {
            "mensaje": f"Resultado para el enfrentamiento {id_enfrentamiento} registrado exitosamente.",
            "enfrentamiento_actualizado": enfrentamiento_data
        }

    except HTTPException as e:
        raise e

    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al registrar el resultado del enfrentamiento: {str(e)}"
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ha ocurrido un error inesperado: {str(e)}"
        )
@app.get("/torneos/{id_torneo}/enfrentamientos_finalizados", response_model=EnfrentamientosTorneoResponse)
async def obtener_enfrentamientos_finalizados(
    id_torneo: int,
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100)
):
    """
    Obtiene los enfrentamientos finalizados de un torneo con paginación para el scroll infinito.
    """
    # Verificar si el torneo existe
    torneo = db.query(Torneos).filter(Torneos.id_torneo == id_torneo).first()
    if not torneo:
        raise HTTPException(status_code=404, detail="Torneo no encontrado.")

    # Buscar enfrentamientos con estado "finalizado" o "empate" y aplicar paginación
    enfrentamientos = (
        db.query(Enfrentamientos)
        .filter(
            Enfrentamientos.id_torneo == id_torneo,
            Enfrentamientos.estado.in_(["finalizado", "empate"])
        )
        .order_by(Enfrentamientos.fecha.desc(), Enfrentamientos.hora.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )
    
    lista_resultados = []
    for enf in enfrentamientos:
        equipo_a = db.query(Equipos).filter(Equipos.Id_team == enf.equipo_a).first()
        equipo_b = db.query(Equipos).filter(Equipos.Id_team == enf.equipo_b).first()

        if not equipo_a or not equipo_b:
            continue

        enfrentamiento_resultado = EnfrentamientoResultado(
            id_enfrentamiento=enf.id_enfrentamiento,
            fecha=enf.fecha,
            hora=enf.hora,
            estado=enf.estado,
            equipo_a=EquipoConResultado(
                id=equipo_a.Id_team,
                nombre=equipo_a.nombreteam,
                logo=equipo_a.logoTeam,
                resultado=enf.resultado_a
            ),
            equipo_b=EquipoConResultado(
                id=equipo_b.Id_team,
                nombre=equipo_b.nombreteam,
                logo=equipo_b.logoTeam,
                resultado=enf.resultado_b
            )
        )
        lista_resultados.append(enfrentamiento_resultado)

    return EnfrentamientosTorneoResponse(
        id_torneo=id_torneo,
        enfrentamientos=lista_resultados
    )   
#------------------------------------------USUARIO----------------------------

# Endpoint GET para obtener todos los usuarios a diferencia de el usuario actual
@app.get("/usuarios/", response_model=List[clie])
async def obtener_usuarios_paginado(
    documento_user: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):  
    documento_user = documento_user.strip().lower()
    
    usuarios = (
        db.query(Registro)
        .filter(func.lower(Registro.documento) != documento_user)
        .offset(skip)
        .limit(limit)
        .all()
    )

    if not usuarios and skip == 0:
        raise HTTPException(status_code=404, detail="No se encontraron usuarios")

    return usuarios


@app.put("/usuarios/actualizar/{documento_user}")
def actualizar_equipo(
    documento_user: int,
    db: Session = Depends(get_db)
):
    
    # documento capitan conexion equipos
    equipo = db.query(Equipos).filter(Equipos.capitan_documento == documento_user).first()

    if not equipo:
        raise HTTPException(status_code=404, detail="No se encontró un equipo con ese documento de capitán")
    

    # documento tiene equipo tabla registro 
    usuario = db.query(Registro).filter(Registro.documento == documento_user).first()

    if not usuario:
        raise HTTPException(status_code=404, detail="No se encontró un usuario con ese documento")

    usuario.equipo_tiene = equipo.Id_team
    db.commit()
    db.refresh(usuario)

    return {"mensaje": "Equipo del usuario actualizado correctamente", "usuario": usuario}




# Configurar el manejador de Socket.IO
socket_manager = SocketManager(app=app, mount_location="/socket.io")

@app.post("/chat/send")
async def send_message(message: Message, db: Session = Depends(get_db)):
    # Obtener información del remitente
    sender = db.query(Registro).filter(Registro.documento == message.sender).first()
    if not sender:
        raise HTTPException(status_code=404, detail="Remitente no encontrado")

    # Crear el nuevo mensaje
    new_message = Mensajes(
        team_id=message.team_id,    
        sender=message.sender,  # Aquí se guarda solo el documento del remitente
        content=message.content,
        timestamp=datetime.now()  # Agregar la hora actual
    )
    db.add(new_message)
    db.commit()
    db.refresh(new_message)

    # Emitir el mensaje en tiempo real a los clientes conectados
    await socket_manager.emit("nuevoMensaje", {
        "team_id": message.team_id,
        "sender": {
            "documento": sender.documento,
            "nombre": sender.nombre,
            "imagen": sender.imagen  # Cambia "imagen" a "profilePicture" si es necesario
        },
        "content": message.content,
        "timestamp": new_message.timestamp.strftime("%Y-%m-%d %H:%M:%S")  # Formatear la hora
    })

    return {"message": "Mensaje enviado correctamente"}


@app.post("/reportar_usuario/")
def reportar_usuario(
    documento_reportante: str = Form(...),
    documento_reportado: str = Form(...),
    motivo: str = Form(...),
    comentario: str = Form(...),
    db: Session = Depends(get_db)
):
    nuevo_reporte = ReporteUsuario(
        documento_reportante=documento_reportante,
        documento_reportado=documento_reportado,
        motivo=motivo,
        comentario=comentario,
        fecha_reporte=datetime.now()
    )
    db.add(nuevo_reporte)
    db.commit()
    db.refresh(nuevo_reporte)
    return {"mensaje": "Reporte enviado correctamente", "reporte_id": nuevo_reporte.id}
    
@app.get("/chat/{team_id}")
def get_messages(team_id: str, db: Session = Depends(get_db)):
    # Obtener los mensajes del equipo
    messages = db.query(Mensajes).filter(Mensajes.team_id == team_id).all()

    # Construir la respuesta con los datos del remitente
    response = []
    for message in messages:
        sender = db.query(Registro).filter(Registro.documento == message.sender).first()
        if not sender:
            # Si el remitente no existe, omitir el mensaje o manejarlo de otra forma
            print(f"⚠️ Remitente no encontrado para el mensaje con ID: {message.id}")
            continue

        response.append({
            "content": message.content,
            "timestamp": message.timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            "sender": {
                "documento": sender.documento,
                "nombre": sender.nombre,
                "imagen": sender.imagen
            }
        })

    return {"messages": response}

    
@app.websocket("/ws/{team_id}")
async def websocket_endpoint(websocket: WebSocket, team_id: int, db: Session = Depends(get_db)):
    await websocket.accept()
    await socket_manager.connect(websocket, team_id)

    try:
        while True:
            data = await websocket.receive_json()  # Se espera JSON del cliente
            documento = data.get("documento")  # ID del usuario que envía el mensaje
            contenido = data.get("content")

            if not documento or not contenido:
                await websocket.send_json({"error": "Datos incompletos"})
                continue

            sender = db.query(Registro).filter(Registro.documento == documento).first()
            if not sender:
                await websocket.send_json({"error": "Usuario no encontrado"})
                continue

            timestamp = datetime.now()

            # Guardar el mensaje en la base de datos (opcional)
            # new_message = Message(team_id=team_id, sender_id=documento, content=contenido, timestamp=timestamp)
            # db.add(new_message)
            # db.commit()

            # Emitir el mensaje a todos los clientes conectados al equipo
            await socket_manager.emit_to_team(team_id, "nuevoMensaje", {
                "team_id": team_id,
                "sender": {
                    "documento": sender.documento,
                    "nombre": sender.nombre,
                    "imagen": sender.imagen
                },
                "content": contenido,
                "timestamp": timestamp.strftime("%Y-%m-%d %H:%M:%S")
            })

    except WebSocketDisconnect:
        await socket_manager.disconnect(websocket, team_id)
        print(f"WebSocket desconectado para el equipo {team_id}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

from uuid import uuid4

UPLOAD_DIR = "media/publicaciones"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/galeria/subir")
async def subir_publicacion(
    id_team: int = Form(...),
    descripcion: str = Form(...),
    tipo_media: str = Form(...),  # 'imagen' o 'video'
    archivo: UploadFile = File(...),
    db: Session = Depends(get_db)  # ⬅️ Esto es lo que te falta
):
    # Validar tipo de media
    if tipo_media not in ['imagen', 'video']:
        raise HTTPException(status_code=400, detail="Tipo de media inválido")

    # Guardar archivo con nombre único
    extension = archivo.filename.split('.')[-1]
    nombre_archivo = f"{uuid4()}.{extension}"
    ruta_archivo = os.path.join(UPLOAD_DIR, nombre_archivo)

    with open(ruta_archivo, "wb") as buffer:
        shutil.copyfileobj(archivo.file, buffer)

    url_final = f"/media/publicaciones/{nombre_archivo}"

    nueva_publicacion = GaleriaEquipo(
        id_team=id_team,
        descripcion=descripcion, 
        tipo_media=tipo_media,
        archivo_url=url_final
    )

    db.add(nueva_publicacion)
    db.commit()
    db.refresh(nueva_publicacion)

    return {"mensaje": "Publicación subida exitosamente", "publicacion": nueva_publicacion.id}

PAGE_SIZE = 10

@app.get("/galeria/{id_team}")
def obtener_galeria(
    id_team: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(PAGE_SIZE, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """
    Obtiene las publicaciones de la galería de un equipo con paginación,
    trayendo las más recientes primero.
    """
    
    # 1. Obtener la consulta base (filtrado por equipo)
    base_query = db.query(GaleriaEquipo).filter_by(id_team=id_team)
    
    # 2. Obtener el total de publicaciones (sin paginación)
    total_publicaciones = base_query.count()

    # 3. Obtener las publicaciones para la página actual (con orden y paginación)
    publicaciones = (
        base_query
        # 🌟 CORRECCIÓN CLAVE: Ordenar por 'id' de forma DESCENDENTE
        #    Esto garantiza que el post con el ID más alto (más reciente) se liste primero.
        #    Si usas una columna de fecha/hora, sería: .order_by(desc(GaleriaEquipo.fecha_creacion))
        .order_by(desc(GaleriaEquipo.id)) 
        .offset(skip)
        .limit(limit)
        .all()
    )
    
    # 4. Devolver la lista y el total
    return {
        "publicaciones": publicaciones,
        "total": total_publicaciones
    }
@app.delete("/galeria/{id_publicacion}")
def eliminar_publicacion(id_publicacion: int, db: Session = Depends(get_db)):
    publicacion = db.query(GaleriaEquipo).filter_by(id=id_publicacion).first()
    if not publicacion:
        raise HTTPException(status_code=404, detail="Publicación no encontrada")
    
    # Eliminar archivo del sistema 
    try:
        os.remove(publicacion.archivo_url.strip('/'))  # quitar la barra inicial si la tiene
    except:
        pass  # archivo ya no existe

    db.delete(publicacion)
    db.commit()
    return {"mensaje": "Publicación eliminada"}
#cambiar correo

def enviar_correo_actualizacion(destinatario: str, nombre_usuario: str, codigo: str):
    """
    Función para enviar un correo con un código de verificación al nuevo correo.
    """
    try:
        with smtplib.SMTP(MAIL_SERVER, MAIL_PORT) as server:
            server.starttls()
            # Usa las variables de entorno
            server.login(MAIL_USERNAME, MAIL_PASSWORD)
            
            # Renderiza la nueva plantilla HTML para la actualización de correo
            template = env.get_template("email_actualizacion.html")
            html_content = template.render(nombre=nombre_usuario, codigo=codigo)

            msg = MIMEMultipart("alternative")
            msg["Subject"] = "¡Confirma tu Nuevo Correo para Barrio Gol!"
            # Usa la variable de entorno
            msg["From"] = MAIL_USERNAME
            msg["To"] = destinatario
            msg.attach(MIMEText(html_content, "html"))
            
            # Usa la variable de entorno
            server.sendmail(MAIL_USERNAME, destinatario, msg.as_string())
            print("Correo de actualización enviado exitosamente.")
            return True, None
    except Exception as e:
        error_msg = f"Error al enviar el correo de actualización: {e}"
        logging.error(error_msg)
        return False, error_msg


# Nuevo endpoint para solicitar el código de actualización de correo
# Se llama cuando el usuario ingresa su nuevo correo y presiona "Enviar código".
@app.post("/solicitar_codigo_cambio_correo")
async def solicitar_codigo_cambio_correo(request: CorreoActualizarRequest, db: Session = Depends(get_db)):
    # 1. Verificar si el nuevo correo ya está en uso por otro usuario
    usuario_existente = db.query(Registro).filter(Registro.correo == request.nuevo_correo).first()
    if usuario_existente and usuario_existente.documento != request.documento:
        raise HTTPException(status_code=400, detail="Este correo ya está asociado a otra cuenta.")

    # 2. Encontrar al usuario actual por su documento
    usuario_actual = db.query(Registro).filter(Registro.documento == request.documento).first()
    if not usuario_actual:
        raise HTTPException(status_code=404, detail="Usuario no encontrado.")

    # 3. Generar un código aleatorio y una fecha de expiración
    codigo = str(random.randint(100000, 999999))
    expiracion = datetime.utcnow() + timedelta(minutes=10)
    
    # 4. Guardar o actualizar el código en la nueva tabla
    codigo_db = db.query(CodigoActualizacionCorreo).filter(CodigoActualizacionCorreo.documento == request.documento).first()
    if codigo_db:
        codigo_db.nuevo_correo = request.nuevo_correo
        codigo_db.codigo = codigo
        codigo_db.expiracion = expiracion
    else:
        nuevo_codigo = CodigoActualizacionCorreo(
            documento=request.documento,
            nuevo_correo=request.nuevo_correo,
            codigo=codigo,
            expiracion=expiracion
        )
        db.add(nuevo_codigo)
    
    db.commit()

    # 5. Enviar el correo con el código
    exito, error_detalle = enviar_correo_actualizacion(request.nuevo_correo, usuario_actual.nombre, codigo)

    if not exito:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al enviar el correo: {error_detalle}")

    return {"mensaje": "Código de verificación enviado a tu nuevo correo."}

# Nuevo endpoint para confirmar el cambio de correo
# Se llama cuando el usuario ingresa el código recibido y presiona "Confirmar".
@app.post("/confirmar_cambio_correo")
async def confirmar_cambio_correo(request: ConfirmarCorreoRequest, db: Session = Depends(get_db)):
    # 1. Encontrar el código de verificación en la base de datos
    codigo_db = db.query(CodigoActualizacionCorreo).filter(
        CodigoActualizacionCorreo.documento == request.documento,
        CodigoActualizacionCorreo.nuevo_correo == request.nuevo_correo
    ).first()

    # 2. Verificar que el código exista, coincida y no esté expirado
    if not codigo_db or codigo_db.codigo != request.codigo or datetime.utcnow() > codigo_db.expiracion:
        raise HTTPException(status_code=400, detail="Código inválido o expirado.")
        
    # 3. Encontrar al usuario actual para actualizar su correo
    usuario = db.query(Registro).filter(Registro.documento == request.documento).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado.")
    
    # 4. Actualizar el correo del usuario
    usuario.correo = request.nuevo_correo
    
    # 5. Eliminar el código temporal de la base de datos
    db.delete(codigo_db)
    db.commit()
    
    return {"mensaje": "¡Correo actualizado exitosamente! ¡A seguir haciendo historia en la cancha!"}
# Crea una función similar a enviar_correo_recuperacion, pero que use el nuevo template
def enviar_correo_registro(destinatario: str, codigo: str):
    try:
        # Usa tu configuración de SMTP
        with smtplib.SMTP(MAIL_SERVER, MAIL_PORT) as server:
            server.starttls()
            server.login(MAIL_USERNAME, MAIL_PASSWORD)
            
            # Carga el nuevo template
            template = env.get_template("email_registro.html")
            html_content = template.render(codigo=codigo)
            
            msg = MIMEMultipart("alternative")
            msg["Subject"] = "Código de Verificación de Cuenta"
            msg["From"] = MAIL_USERNAME
            msg["To"] = destinatario
            msg.attach(MIMEText(html_content, "html"))
            
            server.sendmail(MAIL_USERNAME, destinatario, msg.as_string())
            return True, None
    except Exception as e:
        error_msg = f"Error al enviar el correo de registro: {e}"
        logging.error(error_msg)
        return False, error_msg
    

@app.post("/solicitar_codigo_registro")
async def solicitar_codigo_registro(request: CorreoRegistroRequest, db: Session = Depends(get_db)):
    # 1. Verificar si el correo ya está registrado en la tabla principal
    if db.query(Registro).filter(Registro.correo == request.correo).first():
        raise HTTPException(status_code=400, detail="Este correo ya se encuentra registrado.")
    
    # 2. Generar el código y la fecha de expiración
    codigo = str(random.randint(100000, 999999))
    expiracion = datetime.utcnow() + timedelta(minutes=10)
    
    # 3. Guardar o actualizar el código en la tabla CodigoRegistro
    codigo_registro_existente = db.query(CodigoRegistro).filter(CodigoRegistro.correo == request.correo).first()
    if codigo_registro_existente:
        codigo_registro_existente.codigo = codigo
        codigo_registro_existente.expiracion = expiracion
    else:
        nuevo_codigo = CodigoRegistro(
            correo=request.correo,
            codigo=codigo,
            expiracion=expiracion
        )
        db.add(nuevo_codigo)
    
    db.commit()

    # 4. Enviar el correo
    exito, error_detalle = enviar_correo_registro(request.correo, codigo)

    if not exito:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al enviar el correo: {error_detalle}")

    return {"mensaje": "Código de verificación enviado."}

# Asegúrate de importar esto al principio de tu archivo
# from schemas import CodigoVerificacionRequest, ...
# from models import CodigoRegistro, ...
# ... y otras librerías necesarias

@app.post("/verificar_codigo_registro")
async def verificar_codigo_registro(request: CodigoVerificacionRequest, db: Session = Depends(get_db)):
    # 1. Encontrar el código en la base de datos
    codigo_db = db.query(CodigoRegistro).filter(
        CodigoRegistro.correo == request.correo
    ).first()       

    # 2. Verificar que el código exista, coincida y no esté expirado
    if not codigo_db or codigo_db.codigo != request.codigo or not codigo_db.es_valido():
        raise HTTPException(status_code=400, detail="Código inválido o expirado.")
        
    # 3. Si es válido, lo puedes eliminar de la tabla temporal
    db.delete(codigo_db)
    db.commit()
    
    # 4. Devolver un mensaje de éxito para que el frontend pueda proceder con el registro final
    return {"mensaje": "Código verificado exitosamente."}
from fastapi import APIRouter, Depends, Form, UploadFile, File, Request
from fastapi.responses import HTMLResponse, JSONResponse
from sqlalchemy.orm import Session
from typing import List
from app.core.dependencias import get_db
from app.services.autenticacion_service import crear_usuario

router = APIRouter(tags=["Autenticación"])

@router.post("/procesar-registro")
async def registrar_usuario(
    nombre: str = Form(...),
    apellido1: str = Form(...),
    apellido2: str = Form(None),
    fecha_nacimiento: str = Form(...),
    sexo: str = Form(...),
    correo: str = Form(...),
    contrasena: str = Form(...),
    calle: str = Form(...),
    ne: str = Form(...),
    ni: str = Form(None),
    colonia: str = Form(...),
    alcaldia: str = Form(...),
    estado: str = Form(...),
    cp: str = Form(...),
    referencia: str = Form(...),
    telefono_tipo: List[str] = Form(...),
    telefono_numero: List[str] = Form(...),
    foto: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Endpoint para registrar un nuevo usuario
    """
    try:
        # Preparar datos para el servicio
        datos = {
            "nombre": nombre,
            "apellido1": apellido1,
            "apellido2": apellido2,
            "fecha_nacimiento": fecha_nacimiento,
            "sexo": sexo,
            "correo": correo,
            "contrasena": contrasena,
            "calle": calle,
            "ne": ne,
            "ni": ni,
            "colonia": colonia,
            "alcaldia": alcaldia,
            "estado": estado,
            "cp": cp,
            "referencia": referencia,
            "telefono_tipo": telefono_tipo,
            "telefono_numero": telefono_numero,
            "foto": foto
        }
        
        # Llamar al servicio
        resultado = crear_usuario(db=db, **datos)
        
        return JSONResponse(
            content=resultado,
            status_code=200
        )
        
    except Exception as e:
        # En caso de error
        return JSONResponse(
            content={"error": str(e)},
            status_code=500
        )

@router.get("/CrearCuenta.html", response_class=HTMLResponse)
async def mostrar_registro(request: Request):
    # Si usas templates Jinja2
    from fastapi.templating import Jinja2Templates
    templates = Jinja2Templates(directory="html")
    return templates.TemplateResponse("CrearCuenta.html", {"request": request})

@router.get("/IniciarSesion.html", response_class=HTMLResponse)
async def mostrar_login(request: Request):
    from fastapi.templating import Jinja2Templates
    templates = Jinja2Templates(directory="html")
    return templates.TemplateResponse("IniciarSesion.html", {"request": request})
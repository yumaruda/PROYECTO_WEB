from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional
from app.schemas.domicilio import DomicilioResponse

class UsuarioCreate(BaseModel):
    id_domicilio: int
    nombre: str
    primerapellido: str
    segundoapellido: Optional[str]
    fecha_nacimiento: date
    sexo: Optional[str]
    correo: EmailStr
    contrasena: str

class UsuarioUpdate(BaseModel):
    nombre: Optional[str]
    primerapellido: Optional[str]
    segundoapellido: Optional[str]
    sexo: Optional[str]

class UsuarioResponse(BaseModel):
    id_usuario: int
    nombre: str
    primerapellido: str
    segundoapellido: Optional[str]
    correo: EmailStr

    class Config:
        orm_mode = True

class UsuarioConDomicilio(UsuarioResponse):
    domicilio: DomicilioResponse


class TelefonoUsuarioBase(BaseModel):
    numero: str
    tipo: Optional[str] = None

class TelefonoUsuarioCreate(TelefonoUsuarioBase):
    id_usuario: int

class TelefonoUsuario(TelefonoUsuarioBase):
    id_telefono: int
    id_usuario: int

    class Config:
        from_attributes = True




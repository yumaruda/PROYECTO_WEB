from sqlalchemy import Column, Integer, String, Date, LargeBinary, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Usuario(Base):
    __tablename__ = "usuario"

    id_usuario = Column(Integer, primary_key=True, index=True)
    id_domicilio = Column(Integer, ForeignKey("domicilio.id_domicilio", ondelete="CASCADE"), nullable=False)
    nombre = Column(String(30), nullable=False)
    primerapellido = Column(String(30), nullable=False)
    segundoapellido = Column(String(30))
    fecha_nacimiento = Column(Date, nullable=False)
    sexo = Column(String(10))
    correo = Column(String(100), unique=True, nullable=False)
    contrasena = Column(String(200), nullable=False)

    domicilio = relationship("Domicilio", back_populates="usuarios")
    telefonos = relationship("TelefonoUsuario", back_populates="usuario")
    mascotas = relationship("Mascota", back_populates="usuario")
    citas = relationship("Citas", back_populates="usuario")
    pedidos = relationship("Pedidos", back_populates="usuario", cascade="all, delete-orphan")

class TelefonoUsuario(Base):
    __tablename__ = "telefono_usuario"

    id_telefono = Column(Integer, primary_key=True)
    id_usuario = Column(Integer, ForeignKey("usuario.id_usuario", ondelete="CASCADE"), nullable=False)
    numero = Column(String(15), nullable=False)
    tipo = Column(String(20))

    usuario = relationship("Usuario", back_populates="telefonos")

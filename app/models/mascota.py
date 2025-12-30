from sqlalchemy import (Column, Integer, String, Boolean, Date, Numeric,LargeBinary, ForeignKey, Text)
from sqlalchemy.orm import relationship
from app.core.database import Base

class Mascota(Base):
    __tablename__ = "mascota"

    id_mascota = Column(Integer, primary_key=True)
    id_usuario = Column(Integer, ForeignKey("usuario.id_usuario", ondelete="CASCADE"), nullable=False)
    id_expediente = Column(Integer, ForeignKey("expediente.id_expediente", ondelete="CASCADE"), unique=True)

    nombre = Column(String(50), nullable=False)
    especie = Column(String(30), nullable=False)
    raza = Column(String(30), nullable=False)
    ruac = Column(String(25), nullable=False)
    chip = Column(Boolean, nullable=False)
    color = Column(String(30), nullable=False)
    colo_secundario = Column(String(25))
    foto = Column(LargeBinary)
    fecha_nacimiento = Column(Date)
    peso = Column(Numeric(5, 2), nullable=False)
    tamanio = Column(String(15))
    esterilizado = Column(Boolean)
    senias_particulares = Column(String(100))
    fecha_registro = Column(Date)

    usuario = relationship("Usuario", back_populates="mascotas")
    expediente = relationship("Expediente", back_populates="mascota")
    vacunas = relationship("MascotaVacuna", back_populates="mascota")
    citas = relationship("Citas", back_populates="mascota")

class Expediente(Base):
    __tablename__ = "expediente"

    id_expediente = Column(Integer, primary_key=True)
    fecha = Column(Date)
    descripcion = Column(Text, nullable=False)
    diagnostico = Column(Text, nullable=False)
    tratamiento = Column(Text, nullable=False)

    mascota = relationship("Mascota", back_populates="expediente", uselist=False)
    estudios = relationship("Estudios", back_populates="expediente")

class Estudios(Base):
    __tablename__ = "estudios"

    id_estudio = Column(Integer, primary_key=True, index=True)
    tipo_estudio = Column(String(20), nullable=False)
    fecha = Column(Date)
    archivo = Column(LargeBinary)
    id_expediente = Column(
        Integer,
        ForeignKey("expediente.id_expediente", ondelete="CASCADE"),
        nullable=False
    )

    expediente = relationship("Expediente", back_populates="estudios")
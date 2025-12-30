from sqlalchemy import Column, Integer, String, Text, Date, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Vacuna(Base):
    __tablename__ = "vacuna"

    id_vacuna = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False, unique=True)
    descripcion = Column(Text)

    aplicaciones = relationship("MascotaVacuna", back_populates="vacuna")

class MascotaVacuna(Base):
    __tablename__ = "mascota_vacuna"

    id_mascota_vacuna = Column(Integer, primary_key=True)

    id_mascota = Column(Integer, ForeignKey("mascota.id_mascota", ondelete="CASCADE"))
    id_vacuna = Column(Integer, ForeignKey("vacuna.id_vacuna"))
    id_medico = Column(Integer, ForeignKey("medico.id_empleado"), nullable=True)

    fecha_aplicacion = Column(Date, nullable=False)
    refuerzo = Column(Boolean, default=False)
    observaciones = Column(Text)

    mascota = relationship("Mascota", back_populates="vacunas")
    vacuna = relationship("Vacuna", back_populates="aplicaciones")
    medico = relationship("Medico")

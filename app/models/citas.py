from sqlalchemy import Column, Integer, Date, Time, Text, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.models.enums import ServicioEnum, EstadoEnum

class Citas(Base):
    __tablename__ = "citas"

    id_cita = Column(Integer, primary_key=True)
    id_mascota = Column(Integer, ForeignKey("mascota.id_mascota"))
    id_usuario = Column(Integer, ForeignKey("usuario.id_usuario"))
    id_medico = Column(Integer, ForeignKey("medico.id_empleado"))

    fecha = Column(Date)
    tipo_servicio = Column(Enum(ServicioEnum, name="servicio"))
    estado_cita = Column(Enum(EstadoEnum, name="estado"))
    hora_inicio = Column(Time)
    hora_fin = Column(Time)
    observaciones = Column(Text)

    usuario = relationship("Usuario", back_populates="citas")
    mascota = relationship("Mascota", back_populates="citas")
    medico = relationship("Medico", back_populates="citas")  

from sqlalchemy import Column, Integer, String, Date, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.models.enums import TurnoEnum

class Empleado(Base):
    __tablename__ = "empleado"

    id_empleado = Column(Integer, primary_key=True)
    id_domicilio = Column(Integer, ForeignKey("domicilio.id_domicilio", ondelete="CASCADE"), nullable=False)

    nombre = Column(String(50), nullable=False)
    primerapellido = Column(String(50), nullable=False)
    segundoapellido = Column(String(50))
    fecha_nacimiento = Column(Date, nullable=False)
    correo = Column(String(100), unique=True, nullable=False)
    fecha_contratacion = Column(Date)

    domicilio = relationship("Domicilio", back_populates="empleados")
    medico = relationship("Medico", uselist=False, back_populates="empleado")
    administrador = relationship("Administrador", uselist=False, back_populates="empleado")

class Medico(Base):
    __tablename__ = "medico"

    id_empleado = Column(Integer, ForeignKey("empleado.id_empleado", ondelete="CASCADE"), primary_key=True)
    especialidad = Column(String(50), nullable=False)
    turno = Column(Enum(TurnoEnum))

    empleado = relationship("Empleado", back_populates="medico")
    citas = relationship("Citas", back_populates="medico")

class Administrador(Base):
    __tablename__ = "administrador"

    id_empleado = Column(Integer, ForeignKey("empleado.id_empleado", ondelete="CASCADE"), primary_key=True)
    cargo = Column(String(30), nullable=False)

    empleado = relationship("Empleado", back_populates="administrador")

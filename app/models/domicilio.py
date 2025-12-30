from sqlalchemy import Column, Integer, String
from app.core.database import Base
from sqlalchemy.orm import relationship

class Domicilio(Base):
    __tablename__ = "domicilio"

    id_domicilio = Column(Integer, primary_key=True, index=True)
    calle = Column(String(30), nullable=False)
    num_exterior = Column(String(10), nullable=False)
    num_interior = Column(String(10))
    colonia = Column(String(20), nullable=False)
    alcaldia = Column(String(20), nullable=False)
    estado = Column(String(20), nullable=False)
    cp = Column(String(10), nullable=False)
    referencia = Column(String(100))

    usuarios = relationship("Usuario", back_populates="domicilio")
    empleados = relationship("Empleado", back_populates="domicilio")
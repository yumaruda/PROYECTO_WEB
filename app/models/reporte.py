from sqlalchemy import Column, Integer, String, LargeBinary, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Reporte(Base):
    __tablename__ = "reporte"

    id_reporte = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    tipo = Column(String(50), nullable=False)
    archivo = Column(LargeBinary, nullable=False)

    id_usuario = Column(Integer, ForeignKey("usuario.id_usuario"), nullable=False)

    usuario = relationship("Usuario")

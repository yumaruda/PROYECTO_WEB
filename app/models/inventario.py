from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Inventario(Base):
    __tablename__ = "inventario"

    id_inventario = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), nullable=False)
    cantidad = Column(Integer, nullable=False)
    categoria = Column(String(25), nullable=False)
    marca = Column(String(20), nullable=False)
    presentacion = Column(String(20), nullable=False)
    lote = Column(Integer, nullable=False)
    precio_compra = Column(Integer, nullable=False)
    precio_venta = Column(Integer, nullable=False)
    stock = Column(Integer, nullable=False)
    descripcion = Column(Text)

    id_admin = Column(Integer, ForeignKey("administrador.id_empleado"), nullable=False)

    administrador = relationship("Administrador")

from sqlalchemy import Column, Integer, Date, Time, Text, ForeignKey, DECIMAL
from sqlalchemy.orm import relationship
from app.core.database import Base

class Caja(Base):
    __tablename__ = "caja"

    id_transaccion = Column(Integer, primary_key=True, index=True)
    monto = Column(DECIMAL(10,2), nullable=False)
    fecha = Column(Date)
    hora = Column(Time, nullable=False)
    concepto = Column(Text)

    id_admin = Column(Integer, ForeignKey("administrador.id_empleado"), nullable=False)
    id_cliente = Column(Integer, ForeignKey("usuario.id_usuario"), nullable=False)

    administrador = relationship("Administrador")
    cliente = relationship("Usuario")

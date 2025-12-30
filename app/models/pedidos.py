from sqlalchemy import Column, Integer, Date, Time, Text, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.models.enums import PedidoEnum

class Pedidos(Base):
    __tablename__ = "pedidos"

    id_pedido = Column(Integer, primary_key=True, index=True)
    tipo_pedido = Column(Enum(PedidoEnum, name="pedido"))
    fecha = Column(Date, nullable=False)
    hora = Column(Time, nullable=False)
    observaciones = Column(Text)

    id_usuario = Column(Integer, ForeignKey("usuario.id_usuario"), nullable=False)

    usuario = relationship("Usuario", back_populates="pedidos")

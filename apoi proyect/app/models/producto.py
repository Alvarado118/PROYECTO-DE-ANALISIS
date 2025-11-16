from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime, func
from app.db.session import Base
from sqlalchemy.schema import UniqueConstraint
class Producto(Base):
    __tablename__ = "productos"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(150), nullable=False)
    codigo = Column(String(50), nullable=False)
    descripcion = Column(String(500), nullable=True)
    precio = Column(Float, nullable=False)
    disponible = Column(Boolean, default=True, nullable=False)
    creado_en = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    __table_args__ = (UniqueConstraint("codigo", name="uq_producto_codigo"),)

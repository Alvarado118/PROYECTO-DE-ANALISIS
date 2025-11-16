from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
class ProductoBase(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=150)
    codigo: str = Field(..., min_length=1, max_length=50)
    descripcion: Optional[str] = None
    precio: float = Field(..., ge=0.01, le=1000000.0)
    disponible: Optional[bool] = True
class ProductoCreate(ProductoBase):
    pass
class ProductoUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=1, max_length=150)
    descripcion: Optional[str] = None
    precio: Optional[float] = Field(None, ge=0.01, le=1000000.0)
    disponible: Optional[bool] = None
class ProductoOut(ProductoBase):
    id: int
    creado_en: datetime
    class Config:
        orm_mode = True

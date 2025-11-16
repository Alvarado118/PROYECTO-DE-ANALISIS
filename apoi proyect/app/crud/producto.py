from sqlalchemy.orm import Session
from app.models.producto import Producto
from app.schemas.producto import ProductoCreate, ProductoUpdate
from sqlalchemy.exc import IntegrityError
def get_producto(db: Session, producto_id: int):
    return db.query(Producto).filter(Producto.id == producto_id).first()
def get_productos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Producto).offset(skip).limit(limit).all()
def get_producto_por_codigo(db: Session, codigo: str):
    return db.query(Producto).filter(Producto.codigo == codigo).first()
def create_producto(db: Session, producto_in: ProductoCreate):
    prod = Producto(**producto_in.dict())
    db.add(prod)
    try:
        db.commit()
        db.refresh(prod)
        return prod
    except IntegrityError:
        db.rollback()
        raise
def update_producto(db: Session, db_prod: Producto, cambios: ProductoUpdate):
    for field, value in cambios.dict(exclude_unset=True).items():
        setattr(db_prod, field, value)
    db.add(db_prod)
    db.commit()
    db.refresh(db_prod)
    return db_prod
def delete_producto(db: Session, db_prod: Producto):
    db.delete(db_prod)
    db.commit()

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import SessionLocal
from app.schemas.producto import ProductoCreate, ProductoOut, ProductoUpdate
from app import crud
router = APIRouter()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
@router.post("/", response_model=ProductoOut, status_code=status.HTTP_201_CREATED)
def crear_producto(producto_in: ProductoCreate, db: Session = Depends(get_db)):
    if crud.get_producto_por_codigo(db, producto_in.codigo):
        raise HTTPException(status_code=400, detail="Código ya registrado")
    return crud.create_producto(db, producto_in)
@router.get("/", response_model=List[ProductoOut])
def listar_productos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_productos(db, skip=skip, limit=limit)
@router.get("/{id}", response_model=ProductoOut)
def obtener_producto(id: int, db: Session = Depends(get_db)):
    prod = crud.get_producto(db, id)
    if not prod:
        raise HTTPException(status_code=404, detail="No encontrado")
    return prod
@router.put("/{id}", response_model=ProductoOut)
def actualizar_producto(id: int, cambios: ProductoUpdate, db: Session = Depends(get_db)):
    prod = crud.get_producto(db, id)
    if not prod:
        raise HTTPException(status_code=404, detail="No encontrado")
    return crud.update_producto(db, prod, cambios)
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_producto(id: int, db: Session = Depends(get_db)):
    prod = crud.get_producto(db, id)
    if not prod:
        raise HTTPException(status_code=404, detail="No encontrado")
    crud.delete_producto(db, prod)

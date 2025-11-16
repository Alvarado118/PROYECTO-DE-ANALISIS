import sys
from pathlib import Path

# Asegura que el directorio raíz del proyecto esté en sys.path para permitir
# imports tipo "from app.xxx import ..." cuando se ejecuta python app/main.py
project_root = str(Path(__file__).resolve().parent.parent)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from fastapi import FastAPI
from app.api.routes import router as productos_router
from app.db.session import engine, Base
import app.models.producto as _
app = FastAPI(title="API Inventario - FastAPI + PostgreSQL")
Base.metadata.create_all(bind=engine)
app.include_router(productos_router, prefix="/productos", tags=["Productos"])

if __name__ == "__main__":
    # Ejecutar con: python app/main.py
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)

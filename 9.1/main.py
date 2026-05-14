from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from database import get_db
from models import Product
from schemas import ProductOut

app = FastAPI(title="Task 9.1")


@app.get("/products", response_model=list[ProductOut])
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).order_by(Product.id).all()

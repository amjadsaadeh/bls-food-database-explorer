from fastapi import Depends, FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .database import get_db
from .models import Food
from .schemas import FoodOut

app = FastAPI(title="Meal Importer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/foods", response_model=list[FoodOut])
def search_foods(q: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    return db.query(Food).filter(Food.name.ilike(f"%{q}%")).order_by(Food.name).all()

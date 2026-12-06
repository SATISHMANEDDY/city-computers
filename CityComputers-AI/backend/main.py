from datetime import date
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, HttpUrl
from sqlalchemy import select
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from .builder import router as builder_router
from .database import session
from .models import Product

app = FastAPI(title="City Computers AI", version="0.1.0")
app.include_router(builder_router)
Database = Annotated[Session, Depends(session)]


class ProductView(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    sku: str
    name: str
    category: str
    source: HttpUrl
    reviewed: date
    specifications: dict[str, str | int]


@app.exception_handler(OperationalError)
def database_unavailable(request, exc):
    return JSONResponse(
        {"detail": "Catalogue temporarily unavailable"}, status_code=503
    )


@app.get("/api/products", response_model=list[ProductView])
def products(
    db: Database,
    q: Annotated[str, Query(max_length=100)] = "",
    category: Annotated[str, Query(max_length=48)] = "",
    limit: Annotated[int, Query(ge=1, le=100)] = 24,
    offset: Annotated[int, Query(ge=0)] = 0,
):
    query = select(Product)
    if q.strip():
        query = query.where(Product.name.icontains(q.strip(), autoescape=True))
    if category:
        query = query.where(Product.category == category)
    return db.scalars(
        query.order_by(Product.name, Product.sku).limit(limit).offset(offset)
    ).all()


@app.get("/api/products/{sku}", response_model=ProductView)
def detail(sku: str, db: Database):
    item = db.get(Product, sku)
    if item is None:
        raise HTTPException(404, "Product not found")
    return item

from fastapi import APIRouter, Depends, HTTPException
from app.dependencies.auth import require_admin

from app.dependencies.db import get_db
from app.schemas.product import ProductCreate, ProductOut
from app.services import product_service

router = APIRouter()

@router.get("/", response_model=list[ProductOut])
def get_products(db=Depends(get_db)):
    """Get all products"""
    return product_service.list_products(db)


@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: str, db=Depends(get_db)):
    """Get a specific product"""
    product = product_service.get_product(db, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.post("/", response_model=ProductOut, status_code=201)
def create_product(product: ProductCreate, db=Depends(get_db), admin=Depends(require_admin)):
    """Add a new product"""
    return product_service.create_product(db, product.model_dump())
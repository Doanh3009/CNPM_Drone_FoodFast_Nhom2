from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas import ProductCreate, ProductUpdate, ProductResponse
from app import crud

router = APIRouter()

@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    """Tạo sản phẩm mới"""
    return crud.create_product(db=db, product=product)

@router.get("/", response_model=List[ProductResponse])
def get_products(
    skip: int = 0, 
    limit: int = 100,
    available_only: bool = Query(False, description="Chỉ lấy sản phẩm còn hàng"),
    db: Session = Depends(get_db)
):
    """Lấy danh sách sản phẩm"""
    if available_only:
        products = crud.get_available_products(db, skip=skip, limit=limit)
    else:
        products = crud.get_products(db, skip=skip, limit=limit)
    return products

@router.get("/restaurant/{restaurant_id}", response_model=List[ProductResponse])
def get_products_by_restaurant(restaurant_id: int, db: Session = Depends(get_db)):
    """Lấy sản phẩm theo nhà hàng"""
    products = crud.get_products_by_restaurant(db, restaurant_id=restaurant_id)
    return products

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    """Lấy thông tin sản phẩm"""
    product = crud.get_product_by_id(db, product_id=product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product

@router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product: ProductUpdate, db: Session = Depends(get_db)):
    """Cập nhật sản phẩm"""
    db_product = crud.update_product(db, product_id=product_id, product_update=product)
    if not db_product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return db_product

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    """Xóa sản phẩm"""
    success = crud.delete_product(db, product_id=product_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return None
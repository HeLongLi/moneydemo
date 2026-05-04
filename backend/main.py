from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import crud
import models
import schemas
from database import Base, engine, get_db


Base.metadata.create_all(bind=engine)

app = FastAPI(title="简易进销存系统后端")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "后端启动成功"}


@app.post("/api/login", response_model=schemas.LoginResponse)
def login(login_data: schemas.LoginRequest) -> schemas.LoginResponse:
    if login_data.username == "admin" and login_data.password == "123456":
        return schemas.LoginResponse(success=True, message="登录成功")
    return schemas.LoginResponse(success=False, message="用户名或密码错误")


@app.get("/api/products", response_model=list[schemas.ProductResponse])
def list_products(
    keyword: str | None = Query(default=None),
    db: Session = Depends(get_db),
) -> list[models.Product]:
    return crud.get_products(db, keyword)


@app.post("/api/products", response_model=schemas.ProductResponse)
def create_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db),
) -> models.Product:
    try:
        return crud.create_product(db, product)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/purchases", response_model=schemas.PurchaseResponse)
def create_purchase(
    purchase: schemas.OrderCreate,
    db: Session = Depends(get_db),
) -> schemas.PurchaseResponse:
    try:
        order, updated_stock = crud.create_purchase(db, purchase)
        return schemas.PurchaseResponse(order=order, updated_stock=updated_stock)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/sales", response_model=schemas.SaleResponse)
def create_sale(
    sale: schemas.OrderCreate,
    db: Session = Depends(get_db),
) -> schemas.SaleResponse:
    try:
        order, updated_stock = crud.create_sale(db, sale)
        return schemas.SaleResponse(order=order, updated_stock=updated_stock)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/inventory", response_model=list[schemas.InventoryResponse])
def list_inventory(
    keyword: str | None = Query(default=None),
    db: Session = Depends(get_db),
) -> list[models.Product]:
    return crud.get_products(db, keyword)

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    success: bool
    message: str


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    sku: str = Field(..., min_length=1, max_length=100)
    category: str | None = Field(default=None, max_length=100)
    unit: str | None = Field(default=None, max_length=50)
    stock: int = Field(default=0, ge=0)


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    sku: str
    category: str | None
    unit: str | None
    stock: int
    created_at: datetime


class InventoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    sku: str
    category: str | None
    unit: str | None
    stock: int


class OrderCreate(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)
    remark: str | None = None


class PurchaseOrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    product_id: int
    quantity: int
    remark: str | None
    created_at: datetime


class PurchaseResponse(BaseModel):
    order: PurchaseOrderResponse
    updated_stock: int


class SaleOrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    product_id: int
    quantity: int
    remark: str | None
    created_at: datetime


class SaleResponse(BaseModel):
    order: SaleOrderResponse
    updated_stock: int

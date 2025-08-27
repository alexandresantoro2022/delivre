import uuid
from pydantic import BaseModel

# Shared properties
class ProductBase(BaseModel):
    name: str
    description: str | None = None
    price: float
    image_url: str | None = None

# Properties to receive on item creation
class ProductCreate(ProductBase):
    pass

# Properties to receive on item update
class ProductUpdate(ProductBase):
    pass

# Properties shared by models in DB
class ProductInDBBase(ProductBase):
    id: uuid.UUID
    restaurant_id: uuid.UUID

    class Config:
        from_attributes = True

# Properties to return to client
class Product(ProductInDBBase):
    pass

# Properties stored in DB
class ProductInDB(ProductInDBBase):
    pass

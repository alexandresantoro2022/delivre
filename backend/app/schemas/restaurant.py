import uuid
from pydantic import BaseModel
from .product import Product

# Shared properties
class RestaurantBase(BaseModel):
    name: str
    address: str | None = None
    image_url: str | None = None

# Properties to receive on item creation
class RestaurantCreate(RestaurantBase):
    pass

# Properties to receive on item update
class RestaurantUpdate(RestaurantBase):
    pass

# Properties shared by models in DB
class RestaurantInDBBase(RestaurantBase):
    id: uuid.UUID

    class Config:
        from_attributes = True

# Properties to return to client
class Restaurant(RestaurantInDBBase):
    products: list[Product] = []

# Properties stored in DB
class RestaurantInDB(RestaurantInDBBase):
    pass

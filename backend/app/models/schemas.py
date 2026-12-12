from pydantic import BaseModel, Field
from typing import Optional

class ProductCreate(BaseModel):
    name:str
    sku:str
    category:str

class ReviewCreate(BaseModel):
    text:str = Field(min_length=5,max_length=1000)
    rating: Optional[int] = Field(default=None,ge=1,le=5)
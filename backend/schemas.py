from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class UserBase(BaseModel):
    email: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    role: str
    class Config:
        from_attributes = True

class AssetBase(BaseModel):
    name: str
    category: str
    description: Optional[str] = None
    quantity: int = 1
    status: str = "Available"

class AssetCreate(AssetBase):
    pass

class Asset(AssetBase):
    id: int
    class Config:
        from_attributes = True

class BookingBase(BaseModel):
    asset_id: int
    start_date: datetime
    end_date: datetime

class BookingCreate(BookingBase):
    pass

class Booking(BookingBase):
    id: int
    user_id: int
    status: str
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

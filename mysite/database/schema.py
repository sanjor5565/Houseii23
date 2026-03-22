from pydantic import BaseModel
from typing import Optional, Text
from datetime import date, datetime
from mysite.database.models import RoleChoices


class UserOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    username: str
    password: str
    age:Optional[int]
    phone_number:Optional[str]
    role: RoleChoices

class UserInputSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    username: str
    password: str
    age:Optional[int]
    phone_number:Optional[str]
    role: RoleChoices

class Property(BaseModel):
    id: int
    title: str
    description: str
    creation_at: datetime
    area: int
    price: datetime
    floor: int
    total_floor: int
    condition: Text

class PropertyOutSchema(BaseModel):
    id: int
    title: str
    description: str
    creation_at: datetime
    area: int
    price: datetime
    floor: int
    total_floor: int
    condition: Text


class PropertyInputSchema(BaseModel):
    id: int
    title: str
    description: str
    creation_at: datetime
    area: int
    price: datetime
    floor: int
    total_floor: int
    condition: Text

class CityOutSchema(BaseModel):
    id: int
    city_id: int

class CityInputSchema(BaseModel):
    id: int
    city_id: int

class District(BaseModel):
    id: int
    district_id: int

class DistrictInputSchema(BaseModel):
    id: int
    district_id: int

class DistrictOutSchema(BaseModel):
    id: int
    district_id: int



class Address(BaseModel):
    id: int
    address_id:int

class PropertyImage(BaseModel):
    id: int
    property_id: int

class Review(BaseModel):
    id: int
    rating: int
    property_id: int
    user_id:int

class Seller(BaseModel):
    id: int
    seller_id: int

class HouseSchema(BaseModel):
    GrLivArea: int
    YeraBuilt: int
    GarageCars: int
    TotalBsmtSF: int
    FullBath: int
    OverallQual: int
    Neighborhood: str


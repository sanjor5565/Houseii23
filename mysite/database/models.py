from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Text, Boolean, DateTime, ForeignKey, Date,Enum
from typing import  Optional,List
from enum import Enum as PyEnum
from datetime import datetime


class RoleChoices(str, PyEnum):
    admin = 'admin'
    client = 'client'
    buyer = 'buyer'

class LanguageChoices(str, PyEnum):
    en = 'English'
    ru = 'Russian'
    kg = 'kg'

class PropertyTypeChoices(str, PyEnum):
    apartment = "apartment"
    house = "house"
    plot = "plot"
    commercial = "commercial"


class User(Base):
    __tablename__ = "user"

    id:Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(40))
    username: Mapped[str] = mapped_column(String, unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[Optional[str]] = mapped_column(String, unique=True)
    age: Mapped[Optional[int]] = mapped_column(Integer)
    phone_number: Mapped[Optional[str]] = mapped_column(String)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.client)
    preferred_language: Mapped[LanguageChoices] = mapped_column(Enum(LanguageChoices), default=LanguageChoices.en)

    review_user:Mapped[List['Review']] = relationship(back_populates="user" , cascade='all, delete-orphan')
    seller_user:Mapped[List['Seller']] = relationship(back_populates='seller', cascade='all, delete-orphan')

class Property(Base):
    __tablename__ = "property"

    id:Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title:Mapped[str] = mapped_column(String)
    description:Mapped[str] = mapped_column(Text)
    created_at:Mapped[datetime] = mapped_column(DateTime)
    area:Mapped[int] = mapped_column(Integer)
    price:Mapped[datetime] = mapped_column(Date)
    floor:Mapped[int] = mapped_column(Integer)
    total_floor:Mapped[int] = mapped_column(Integer)
    condition:Mapped[Text] = mapped_column(Text)
    documents:Mapped[Boolean] = mapped_column(Boolean)



    region_property:Mapped[List['Region']] = relationship(back_populates="region" , cascade='all, delete-orphan')
    city_property:Mapped[List['City']] = relationship(back_populates="city" , cascade='all, delete-orphan')
    district_property:Mapped[List['District']] = relationship(back_populates="district" , cascade='all, delete-orphan')
    address_property:Mapped[List['Address']] = relationship(back_populates="address" ,  cascade='all, delete-orphan')
    images: Mapped[list["PropertyImage"]] = relationship(
        back_populates="property"
    )
    reviews: Mapped[List['Review']] = relationship(back_populates='property',
                                                   cascade="all, delete-orphan")
class Region(Base):
    __tablename__ = "region"
    id:Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    region_id:Mapped[int] = mapped_column(ForeignKey('property.id'))
    region:Mapped[Property] = relationship(back_populates='region_property')

class City(Base):
    __tablename__ = "city"

    id:Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_id:Mapped[int] = mapped_column(ForeignKey('property.id'))
    city:Mapped[Property] = relationship(back_populates='city_property')

class District(Base):
    __tablename__ = "district"

    id:Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    district_id:Mapped[int] = mapped_column(ForeignKey('property.id'))
    district:Mapped[Property] = relationship(back_populates='district_property')

class Address(Base):
    __tablename__ = "address"

    id:Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    address_id:Mapped[int] = mapped_column(ForeignKey('property.id'))
    address:Mapped[Property] = relationship(back_populates='address_property')

class PropertyImage(Base):
    __tablename__ = "property_image"

    id:Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    property_id: Mapped[int] = mapped_column(ForeignKey("property.id"))

    property: Mapped["Property"] = relationship(
        back_populates="images"
    )

class Review(Base):
    __tablename__ = "review"
    id:Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    rating: Mapped[int] = mapped_column(Integer)
    property_id: Mapped[int] = mapped_column(ForeignKey("property.id"))
    property: Mapped["Property"] = relationship(back_populates="reviews")
    user_id:Mapped[int] = mapped_column(ForeignKey('user.id'))
    user:Mapped[User] = relationship(back_populates='review_user')

class Seller(Base):
    __tablename__ = "seller"

    id:Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    seller_id:Mapped[int] = mapped_column(ForeignKey('user.id'))
    seller:Mapped[User] = relationship(back_populates='seller_user')
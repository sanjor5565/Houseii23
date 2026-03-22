from mysite.database.models import District
from mysite.database.schema import DistrictOutSchema, DistrictInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
from typing import List

district_router = APIRouter(prefix="/district", tags=["district CRUD"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@district_router.post('/', response_model=DistrictOutSchema)
async def create_district(district: DistrictInputSchema, db: Session = Depends(get_db)):
    district_db = District(**district.dict())
    db.add(district_db)
    db.commit()
    db.refresh(district_db)
    return district_db


@district_router.get('/', response_model=List[DistrictOutSchema])
async def list_district(db: Session = Depends(get_db)):
    return db.query(District).all()


@district_router.get('/{district_id}', response_model=DistrictOutSchema)
async def detail_property(district_id: int, db: Session = Depends(get_db)):
    district= db.query(District).filter(District.id == district_id).first()
    if not district:
        raise HTTPException(status_code=404, detail="district not found")
    return district


@district_router.put('/{district_id}', response_model=dict)
async def update_district(district_id: str, district: DistrictInputSchema,
                      db: Session = Depends(get_db)):
    district_db = db.query(District).filter(District.id == district_id).first()
    if not district_db:
        raise HTTPException(status_code=404, detail="District not found")

    for key, value in district.dict().items():
        setattr(district_db, key, value)

    db.commit()
    db.refresh(district_db)
    return {'message': 'District updated'}


@district_router.delete('/{district_id}', response_model=dict)
async def delete_district(district_id: int, db: Session = Depends(get_db)):
    district_db = db.query(District).filter(District.id == district_id).first()
    if not district_db:
        raise HTTPException(status_code=404, detail="District not found")

    db.delete(district_db)
    db.commit()
    return {'message': 'District deleted'}
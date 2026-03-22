from pydantic import BaseModel
from typing import Optional

class GradeBase(BaseModel):
    name: str

class GradeCreate(GradeBase):
    pass

class Grade(GradeBase):
    id: int
    class Config:
        orm_mode = True

class RegionBase(BaseModel):
    name: str

class RegionCreate(RegionBase):
    pass

class Region(RegionBase):
    id: int
    class Config:
        orm_mode = True

class ContactBase(BaseModel):
    name: str
    specialty: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    grade_id: Optional[int] = None
    am_work: Optional[str] = None
    region_id: Optional[int] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None

class ContactCreate(ContactBase):
    pass

class Contact(ContactBase):
    id: int
    class Config:
        orm_mode = True

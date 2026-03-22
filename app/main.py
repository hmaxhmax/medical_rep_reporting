from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import app.models as models, app.schemas as schemas, app.crud as crud
from app.database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)
app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/grades/", response_model=schemas.Grade)
def create_grade(grade: schemas.GradeCreate, db: Session = Depends(get_db)):
    return crud.create_grade(db=db, grade=grade)

@app.get("/grades/", response_model=list[schemas.Grade])
def read_grades(db: Session = Depends(get_db)):
    return crud.get_grades(db=db)

@app.post("/regions/", response_model=schemas.Region)
def create_region(region: schemas.RegionCreate, db: Session = Depends(get_db)):
    return crud.create_region(db=db, region=region)

@app.get("/regions/", response_model=list[schemas.Region])
def read_regions(db: Session = Depends(get_db)):
    return crud.get_regions(db=db)

@app.post("/contacts/", response_model=schemas.Contact)
def create_contact(contact: schemas.ContactCreate, db: Session = Depends(get_db)):
    return crud.create_contact(db=db, contact=contact)

@app.get("/contacts/", response_model=list[schemas.Contact])
def read_contacts(db: Session = Depends(get_db)):
    return crud.get_contacts(db=db)

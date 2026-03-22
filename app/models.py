from sqlalchemy import Column, Integer, String, Text, DECIMAL, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Grade(Base):
    __tablename__ = "grades"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(10), unique=True, nullable=False)
    contacts = relationship("Contact", back_populates="grade")

class Region(Base):
    __tablename__ = "regions"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    contacts = relationship("Contact", back_populates="region")

class Contact(Base):
    __tablename__ = "contacts"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    specialty = Column(String(100))
    address = Column(Text)
    phone = Column(String(50))
    email = Column(String(100))
    grade_id = Column(Integer, ForeignKey("grades.id"))
    am_work = Column(String(100))
    region_id = Column(Integer, ForeignKey("regions.id"))
    latitude = Column(DECIMAL(9, 6))
    longitude = Column(DECIMAL(9, 6))

    grade = relationship("Grade", back_populates="contacts")
    region = relationship("Region", back_populates="contacts")

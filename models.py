from sqlalchemy import Column, Integer, String
from database import Base

# creating citizens table to store population details
class Citizen(Base):
    __tablename__ = "citizens"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    phone_number = Column(String) 

# creating crimes table to store crime details and crime location information
class Crime(Base):
    __tablename__ = "crimes"

    timestamp = Column(String)
    id = Column(Integer, primary_key=True)
    title = Column(String)
    latitude = Column(String)
    longitude = Column(String)

# creating table to store phone movement/location history of citizens
class PhoneLocation(Base):
    __tablename__ = "phone_locations"
    id = Column(Integer, primary_key=True)
    citizen_id = Column(Integer)
    latitude = Column(String)
    longitude = Column(String)
    timestamp = Column(String)
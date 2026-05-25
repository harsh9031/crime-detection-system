# importing FastAPI, database connection, models, DB sessions, and math functions for GPS distance calculation
from fastapi import FastAPI
from database import engine, Base
from models import Citizen, Crime, PhoneLocation
from database import SessionLocal
from math import radians, sin, cos, sqrt, atan2

# creating FastAPI application and creating all database tables inside crime.db
app = FastAPI()
Base.metadata.create_all(bind=engine)

# creating home route that returns a simple response when browser opens the main URL
@app.get('/')
def home():
    return {'message' :'crime detection system'}

# creating API to add a new citizen into database
@app.post("/citizen")
def create_citizen(name: str, phone_number: str):

    db = SessionLocal()

    new_citizen = Citizen(
    name=name,
    phone_number=phone_number
)
    db.add(new_citizen)
    db.commit()
    return {"message": "Citizen added successfully"}

    return {
        "name": name,
        "phone_number": phone_number
    }

# creating API to fetch all citizens from database
@app.get("/citizens")
def get_citizens():

    db = SessionLocal()
    citizens = db.query(Citizen).all()
    return citizens

# creating API to store crime details into database
@app.post("/crime")
def create_crime(
    timestamp: str,
    title: str,
    latitude: str,
    longitude: str
):

    db = SessionLocal()

    new_crime = Crime(
        title=title,
        latitude=latitude,
        longitude=longitude,
        timestamp=timestamp
    )

    db.add(new_crime)

    db.commit()

    return {"message": "Crime added successfully"}

# creating API to fetch all crime records from database
@app.get("/crimes")
def get_crimes():

    db = SessionLocal()

    crimes = db.query(Crime).all()

    return crimes

# creating API to store phone location history of citizens
@app.post("/location")
def add_location(
    citizen_id: int,
    latitude: str,
    longitude: str,
    timestamp: str
):

    db = SessionLocal()

    new_location = PhoneLocation(
        citizen_id=citizen_id,
        latitude=latitude,
        longitude=longitude,
        timestamp=timestamp
    )

    db.add(new_location)

    db.commit()

    return {"message": "Location added successfully"}

# creating API to fetch phone location records from database
@app.get("/locations")
def get_locations():

    db = SessionLocal()

    locations = db.query(PhoneLocation).limit(500).all()

    return locations

# finding citizens who were near crime location at the same crime time
@app.get("/suspects")
def find_suspects(crime_id: int):

    db = SessionLocal()

    crime = db.query(Crime).filter(Crime.id == crime_id).first()

    locations = db.query(PhoneLocation).all()

    suspects = []

    for location in locations:
        if location.timestamp != crime.timestamp:
            continue

        distance = calculate_distance(
            crime.latitude,
            crime.longitude,
            location.latitude,
            location.longitude
        )

        if distance <= 1:

            suspects.append({
                "citizen_id": location.citizen_id,
                "distance_km": distance
            })

    return suspects

# calculating GPS distance between crime location and phone location
def calculate_distance(lat1, lon1, lat2, lon2):

    R = 6371

    dlat = radians(float(lat2) - float(lat1))
    dlon = radians(float(lon2) - float(lon1))

    a = (
        sin(dlat / 2) ** 2
        + cos(radians(float(lat1)))
        * cos(radians(float(lat2)))
        * sin(dlon / 2) ** 2
    )

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    distance = R * c

    return distance
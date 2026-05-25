# importing tools for fake data generation, database connection, random movement generation, and timestamp creation
from faker import Faker
from database import SessionLocal
from models import Citizen,PhoneLocation
import random
from datetime import datetime, timedelta

fake = Faker()

db = SessionLocal()

for i in range(1000):
    new_citizen = Citizen(
    name=fake.name(),
    phone_number=fake.phone_number()
)   
    db.add(new_citizen)
    
db.commit()

print("1000 fake citizens added")


citizens = db.query(Citizen).all()
start_time = datetime.now()

for citizen in citizens:

    home_lat = random.uniform(17.3000, 17.5000)

    home_lon = random.uniform(78.4000, 78.6000)

    for hour in range(24):

        location = PhoneLocation(

            citizen_id=citizen.id,

            latitude=str(
                home_lat + random.uniform(-0.01, 0.01)
            ),

            longitude=str(
                home_lon + random.uniform(-0.01, 0.01)
            ),

            timestamp=str(
             (start_time + timedelta(hours=hour)).replace(microsecond=0)
                )
            )
        

       

        db.add(location)
db.commit()

print("Fake location data added")

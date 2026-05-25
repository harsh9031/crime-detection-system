# Crime Detection & Suspect Tracking System

A backend-powered crime investigation and suspect detection system built using FastAPI, SQLAlchemy, and SQLite.

This project simulates real-world phone tracking data for thousands of citizens and identifies potential suspects based on:

- GPS proximity to crime scene
- Timestamp matching
- Geospatial distance calculation

The system uses backend APIs to register crimes, track citizen movement, and generate suspect pools automatically.

---

# Features

- Citizen registration system
- Crime registration APIs
- Phone location tracking
- Fake GPS data generation using Faker
- Timestamp-based filtering
- Distance-based suspect detection
- REST API architecture
- Swagger UI testing support
- Geospatial filtering using Haversine Formula

---

# Tech Stack

- Python
- FastAPI
- SQLAlchemy ORM
- SQLite
- Faker
- REST APIs
- Swagger/OpenAPI
- GPS Distance Calculation (Haversine Formula)

---

# Database Tables

## Citizens
Stores citizen information:
- id
- name
- phone_number

## Crimes
Stores crime details:
- id
- title
- latitude
- longitude
- timestamp

## Phone Locations
Stores citizen movement history:
- citizen_id
- latitude
- longitude
- timestamp

---

# Project Workflow

1. Generate fake citizens
2. Simulate hourly GPS movement
3. Store location history in database
4. Register crimes using APIs
5. Match nearby citizens using:
   - timestamp filtering
   - GPS distance calculation
6. Return suspect pool

---

# API Endpoints

## Citizens
- POST `/citizen`
- GET `/citizens`

## Crimes
- POST `/crime`
- GET `/crimes`

## Locations
- POST `/location`
- GET `/locations`

## Suspect Detection
- GET `/suspects`

---

# How Suspect Detection Works

The system:
1. Fetches crime location and timestamp
2. Fetches all phone location records
3. Filters records with matching timestamps
4. Calculates GPS distance between:
   - crime location
   - citizen phone location
5. Returns citizens within configured radius

---

# Run Project

## Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy faker

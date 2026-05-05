from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

import models, schemas, crud
from database import engine, get_db

# Create models if they don't exist
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Event Registration API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all origins for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/events/", response_model=schemas.EventResponse, status_code=201)
def create_event(event: schemas.EventCreate, db: Session = Depends(get_db)):
    return crud.create_event(db=db, event=event)

@app.get("/events/", response_model=List[schemas.EventResponse])
def read_events(search: str = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    if search:
        return crud.search_events(db, search)
    return crud.get_events(db, skip=skip, limit=limit)

@app.post("/registrations/", response_model=schemas.RegistrationResponse, status_code=201)
def register_for_event(registration: schemas.RegistrationCreate, db: Session = Depends(get_db)):
    return crud.register_user(db=db, registration=registration)

@app.get("/events/{event_id}/registrations/", response_model=List[schemas.RegistrationResponse])
def read_event_registrations(event_id: int, db: Session = Depends(get_db)):
    return crud.get_registrations(db, event_id=event_id)

@app.get("/registrations/", response_model=List[schemas.RegistrationResponse])
def read_all_registrations(db: Session = Depends(get_db)):
    return crud.get_all_registrations(db)

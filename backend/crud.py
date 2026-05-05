from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
import models, schemas

def get_events(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Event).offset(skip).limit(limit).all()

def search_events(db: Session, query: str):
    return db.query(models.Event).filter(models.Event.name.ilike(f"%{query}%")).all()

def create_event(db: Session, event: schemas.EventCreate):
    db_event = models.Event(
        name=event.name,
        date=event.date,
        total_capacity=event.total_capacity,
        remaining_capacity=event.total_capacity
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event

def get_registrations(db: Session, event_id: int):
    return db.query(models.Registration).filter(models.Registration.event_id == event_id).all()

def get_all_registrations(db: Session):
    return db.query(models.Registration).all()

def register_user(db: Session, registration: schemas.RegistrationCreate):
    try:
        # Start transaction and lock the event row for update to prevent concurrent overbooking
        event = db.query(models.Event).filter(models.Event.id == registration.event_id).with_for_update().first()
        
        if not event:
            raise HTTPException(status_code=404, detail="Event not found")
        
        if event.remaining_capacity <= 0:
            raise HTTPException(status_code=400, detail="Event is at full capacity")
            
        # Check if user already registered for this event
        existing_reg = db.query(models.Registration).filter(
            models.Registration.event_id == registration.event_id,
            models.Registration.user_email == registration.user_email
        ).first()
        if existing_reg:
            raise HTTPException(status_code=400, detail="User already registered for this event")
            
        # Proceed with registration
        db_registration = models.Registration(
            event_id=registration.event_id,
            user_name=registration.user_name,
            user_email=registration.user_email
        )
        
        event.remaining_capacity -= 1
        db.add(db_registration)
        db.commit()
        db.refresh(db_registration)
        return db_registration
        
    except HTTPException:
        db.rollback()
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

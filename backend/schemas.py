from pydantic import BaseModel, ConfigDict
from datetime import date, datetime
from typing import List

class EventBase(BaseModel):
    name: str
    date: date
    total_capacity: int

class EventCreate(EventBase):
    pass

class EventResponse(EventBase):
    id: int
    remaining_capacity: int
    
    model_config = ConfigDict(from_attributes=True)

class RegistrationBase(BaseModel):
    user_name: str
    user_email: str

class RegistrationCreate(RegistrationBase):
    event_id: int

class RegistrationResponse(RegistrationBase):
    id: int
    event_id: int
    registered_at: datetime
    
    model_config = ConfigDict(from_attributes=True)
# we are using this to prevent error
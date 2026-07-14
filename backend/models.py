from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class Event(BaseModel):
    title: str
    date: str
    time: str
    location: str
    description: str
    image: str
    category: str
    featured: bool = False

class Project(BaseModel):
    title: str
    description: str
    status: str  # ongoing, upcoming, completed
    start_date: str
    end_date: Optional[str] = None
    budget: Optional[float] = None
    image: str

class Ministry(BaseModel):
    name: str
    description: str
    leader: str
    meeting_time: str
    location: str
    image: str
    category: str  # youth, children, men, women, prayer, media

class Contact(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    message: str
    created_at: datetime = Field(default_factory=datetime.now)

class Testimony(BaseModel):
    name: str
    testimony: str
    date: datetime = Field(default_factory=datetime.now)
    approved: bool = False

class Leader(BaseModel):
    name: str
    position: str
    bio: str
    image: str
    email: Optional[str] = None

class Donation(BaseModel):
    name: str
    email: str
    phone: str
    amount: float
    category: str
    payment_method: str
    message: Optional[str] = None
    transaction_id: Optional[str] = None
    status: str = "pending"
    created_at: datetime = Field(default_factory=datetime.now)
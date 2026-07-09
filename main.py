from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app=FastAPI()
events =[
    {
        "id": 1,
        "title": "Python Backend Workshop",
        "category": "Workshop",
        "location": "Hyderabad",
        "date": "2026-07-20",
        "organizer": "Code Club",
        "capacity": 100,
        "is_open": True
    },
    {
        "id": 2,
        "title": "Tech Career Fair",
        "category": "Career",
        "location": "Bengaluru",
        "date": "2026-07-25",
        "organizer": "Career Connect",
        "capacity": 300,
        "is_open": True
    },

    {
        "id": 3,
        "title": "Cultural Evening",
        "category": "Cultural",
        "location": "Hyderabad",
        "date": "2026-08-02",
        "organizer": "Arts Forum",
        "capacity": 500,
        "is_open": False
    }
]

class EventCreate(BaseModel):
    title: str
    category:str
    location: str
    date: str
    organizer:str
    capacity:int
    is_open: bool

class EventUpdate(BaseModel):
    title: str
    category:str
    location: str
    date: str
    organizer:str
    capacity:int
    is_open: bool
    
class EventPatch(BaseModel):
    title: Optional[str]=None
    category:Optional[str]=None
    location: Optional[str]=None
    date:Optional[str]=None
    organizer:Optional[str]=None
    capacity:Optional[int]=None
    is_open: Optional[bool]=None
    
@app.get("/")
def get():
    return {
        "message":"Events API is running"
    }


@app.get("/events")
def get_events():
    return events


@app.get("/events/{event_id}")
def get_event(event_id: int):
    for event in events:
        if event["id"]==event_id:
            return event
    raise HTTPException(status_code=404,detail="id not found")

@app.get('/category')
def get_event_by_category(category:str|None=None):
    if category is not None:
        filtered_events=[]
        for event in events:
            if event["category"].lower()==category.lower():
                filtered_events.append(event)
        return filtered_events
    return events
            

@app.post('/events', status_code=201)
def create_event(event: EventCreate):

    new_id = max((eventt["id"] for eventt in events), default=0) + 1

    new_event = {
        "id": new_id,
        "title": event.title,
        "category": event.category,
        "location": event.location,
        "date": event.date,
        "organizer": event.organizer,
        "capacity": event.capacity,
        "is_open": event.is_open
    }

    events.append(new_event)

    return {
        "message": "Event Added Successfully",
        "event": new_event
    }


@app.put('/events/{event_id}')
def create_event(event_id:int,event: EventUpdate):
    for eventt in events:
        if(eventt["id"]==event_id):
            eventt.update(event.model_dump())
        return {
            "message": "Event Updated Successfully",
            "event": event
        }
    raise HTTPException(status_code=404, detail="Event not found")

@app.patch("/events/{event_id}")
def patch_event(event_id: int, event: EventPatch):
    for eventt in events:
        if eventt["id"] == event_id:
            if event.title is not None:
                eventt["title"] = event.title
            if event.category is not None:
                eventt["category"] = event.category
            if event.location is not None:
                eventt["location"] = event.location
            if event.date is not None:
                eventt["date"] = event.date
            if event.organizer is not None:
                eventt["organizer"] = event.organizer
            if event.capacity is not None:
                eventt["capacity"] = event.capacity
            if event.is_open is not None:
                eventt["is_open"] = event.is_open
            return {
                "message": "Event Updated Successfully",
                "event": eventt
            }

    raise HTTPException(status_code=404, detail="Event not found")

@app.delete("/events/{event_id}")
def delete_event(event_id: int):
    for event in events:
        if event["id"] == event_id:
            events.remove(event)
            return {
                "message": "Event Deleted Successfully",
                "event": event
            }

    raise HTTPException(status_code=404, detail="Event not found")
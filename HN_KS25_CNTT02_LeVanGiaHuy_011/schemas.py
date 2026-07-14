from pydantic import BaseModel

class MeetingRespone(BaseModel):
    id :int
    room_name :str
    floor :str
    capacity :int
    status :str

class MeetingAdd(BaseModel):
    room_name :str
    floor :str
    capacity :int
    status :str

class MeetingUpdate(BaseModel):
    room_name :str
    floor :str
    capacity :int
    status :str
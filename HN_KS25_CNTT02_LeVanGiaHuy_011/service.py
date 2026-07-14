from sqlalchemy.orm import Session
from models import MeetingModel
from schemas import MeetingAdd,MeetingUpdate


def get_room_byid(meet:MeetingModel,id:int,db:Session):
    room=db.query(meet).filter(meet.id == id).first()
    if room == None:
        return 1
    return room

def s_delete_room(meet:MeetingModel,id:int,db:Session):
    room=db.query(meet).filter(meet.id == id).first()
    if room == None:
        return 1
    meet.delete(room)
    meet.commit()


def update_room(meet:MeetingUpdate,id:int,db:Session):
    room=db.query(meet).filter(meet.id == id).first()
    room.room_name = meet.room_name
    room.floor = meet.floor
    room.capacity = meet.capacity
    room.status = meet.status
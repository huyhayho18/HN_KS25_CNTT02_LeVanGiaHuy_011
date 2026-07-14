from fastapi import FastAPI,HTTPException,Depends,status
from database import *
from models import * 
from schemas import *
from service import *

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def start():
    return {
        "message":"API đang chạy"
    }



@app.get("/meeting_rooms/{room_id}",response_model=MeetingRespone,status_code=status.HTTP_200_OK)
def get_room_by_id(meet:MeetingModel,id:int,db:Session=Depends(get_db)):
    room = get_room_byid(meet,id,db)
    if room == 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy phòng họp"
        )
    return room

@app.delete("/meeting_rooms/{room_id}",response_model=MeetingModel,status_code=status.HTTP_200_OK)
def delete_room(meet:MeetingModel,id:int,db:Session=Depends(get_db)):
    room = s_delete_room(meet,id,db)
    if room == 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy phòng họp"
        )
    return room

@app.put("/meeting_rooms/{room_id}",response_model=MeetingModel,status_code=status.HTTP_200_OK)
def update(meet:MeetingModel,id:int,db:Session=Depends(get_db)):
    room = update_room(meet,id,db)
    if room == 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy phòng họp"
        )
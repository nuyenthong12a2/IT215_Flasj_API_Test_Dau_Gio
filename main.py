from fastapi import FastAPI,HTTPException , status,Request 
from pydantic import BaseModel ,Field 
from datetime import datetime 
from typing import Optional 



flights_db = [
    {"id": 1, "flight_number": "VN-213", "destination": "Da Nang", "available_seats": 45, "status": "scheduled", "created_at": "2026-07-01T06:00:00Z"},
    {"id": 2, "flight_number": "VJ-122", "destination": "Phu Quoc", "available_seats": 12, "status": "scheduled", "created_at": "2026-07-01T07:30:00Z"}
]

app= FastAPI(title="Bài tập kiểm tra đầu giờ")

@app.get("/tickets",tags=["API lấy danh sách toàn bộ vé đã đặt"],status_code=status.HTTP_200_OK)
def get_flights():
 return flights_db

# class Create_flight(BaseModel):
#     flight_number = Field(str,min_length=5,max_length=10),
#     destination = Field(str,gt=0),
#     available_seats = Field(int,gt=0)
    

@app.post("/post",tags=["Tạo một chuyến bay mới"],status_code=status.HTTP_201_CREATED)
def create_flight(status:Optional[str]=None,request:Request=None):
    for f in flights_db:
        if f["id"] == id:
            raise HTTPException (status_code=400,detail="Trùng lặp ID trong hệ thống chuyến bay !")
     
        
    


    
   
    
   


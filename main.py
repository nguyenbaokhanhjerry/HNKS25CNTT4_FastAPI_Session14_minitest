from fastapi import FastAPI
from database import Base,engine,get_db
import services,schemas
from fastapi import Depends,HTTPException
from sqlalchemy.orm import Session
from models import Team
Base.metadata.create_all(bind=engine)
app=FastAPI()
@app.get("/")
def root():
    return {"message":"World Cup API is running"}
@app.get("/teams")
def teams(db:Session=Depends(get_db)):
    return services.get_all(db)
@app.get("/teams/{team_id}")
def team(team_id:int,db:Session=Depends(get_db)):
    t=services.get_by_id(db,team_id)
    if not t: 
        raise HTTPException(404,"Team not found")
    return t
@app.post("/teams")
def create(team:schemas.TeamCreate,db:Session=Depends(get_db)):
    return services.create(db,team)
@app.put("/teams/{team_id}")
def update(team_id:int,team:schemas.TeamCreate,db:Session=Depends(get_db)):
    t=services.update(db,team_id,team)
    if not t: 
        raise HTTPException(404,"Team not found")
    return t
@app.delete("/teams/{team_id}")
def delete(team_id:int,db:Session=Depends(get_db)):
    if not services.delete(db,team_id): 
        raise HTTPException(404,"Team not found")
    return {"message":"Delete successfully"}
@app.get("/teams/search")
def search(keyword:str,db:Session=Depends(get_db)):
    return services.search(db,keyword)
@app.get("/teams/sort")
def sort(order:str="desc",db:Session=Depends(get_db)):
    return services.sort(db,order)

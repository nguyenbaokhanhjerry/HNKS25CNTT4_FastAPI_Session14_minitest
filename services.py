from models import Team
def get_all(db): 
    return db.query(Team).all()
def get_by_id(db,i): 
    return db.query(Team).filter(Team.id==i).first()
def create(db,t):
    o=Team(**t.dict()); db.add(o); db.commit(); db.refresh(o); 
    return o
def update(db,i,t):
    o=get_by_id(db,i)
    if not o:
        return None
    o.country_name,o.coach_name,o.group_name,o.points=t.country_name,t.coach_name,t.group_name,t.points
    db.commit(); db.refresh(o);
    return o
def delete(db,i):
    o=get_by_id(db,i)
    if not o:
        return False
    db.delete(o); db.commit(); 
    return True
def search(db,k): 
    return db.query(Team).filter(Team.group_name.like(f"%{k}%")).all()
def sort(db,order="desc"):
    return db.query(Team).order_by(Team.points.asc() 
    if order=="asc" 
    else Team.points.desc()).all()

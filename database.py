from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker
DB_URL="mysql+pymysql://root:Khanh2409%40@localhost/worldcup_db"
engine=create_engine(DB_URL)
SessionLocal=sessionmaker(bind=engine,autocommit=False,autoflush=False)
Base=declarative_base()
def get_db():
    db=SessionLocal()
    try: yield db
    finally: db.close()

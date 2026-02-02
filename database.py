from sqlalchemy.orm import sessionmaker 
from sqlalchemy import create_engine

db_url = "postgresql://puskarsitoula:@localhost:5432/fastapi"
engine = create_engine(db_url)
Session_local = sessionmaker(autocommit=False,autoflush=False,bind=engine)
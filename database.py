from sqlalchemy.orm import sessionmaker 
from sqlalchemy import create_engine

db_url = "postgresql://puskarsitoula:password@localhost:5432/postgresql"
engine = create_engine(db_url)
Session = sessionmaker(autocommit=False,autoflush=False,bind=engine)
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Using a separate database for IAM as per microservices best practices
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:1234@localhost/zoo_iam"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

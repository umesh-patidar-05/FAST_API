from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Database URL
# NOTE: the database name was cut off in the photo - change "employee_db" to yours
DATABASE_URL = "mysql+pymysql://root:%40umesh2005@localhost:3306/employee_management1"

# Create Engine
engine = create_engine(
    DATABASE_URL,
    echo=True
)

# Create Session Factory
SessionLocal = sessionmaker(
    bind=engine
)

# Base Class
class Base(DeclarativeBase):
    pass

# Database Dependency
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()
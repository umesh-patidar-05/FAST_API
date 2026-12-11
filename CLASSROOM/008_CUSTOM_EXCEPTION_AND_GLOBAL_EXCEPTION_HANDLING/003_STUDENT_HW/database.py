from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

url="mysql+pymysql://root:%40umesh2005@localhost:3306/student_db1"  # your password contain @ that why we % 40


engine=create_engine(url,echo=True)
print("sql alchemy engine created successfully")



sessionlocal=sessionmaker(bind=engine)
print("session factor created")

class Base(DeclarativeBase):
    pass

# dependency function

def get_db():
    db=sessionlocal()
    try:
        yield db

    finally:
        db.close()

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase,sessionmaker

url="mysql+pymysql://root:%40umesh2005@localhost:3306/student_db1"  
engine=create_engine(url,echo=True)

sessionlocal=sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

def get_db():
    db=sessionlocal()
    
    try:
        yield db
    finally:
        db.close()
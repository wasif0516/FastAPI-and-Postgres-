import os 
from dotenv import load_dotenv
from sqlalchemy import create_engine,text, Column, String, Integer
from sqlalchemy.orm import DeclarativeBase, sessionmaker
load_dotenv()
#get the url from the .env file
DATABASE_URL = os.getenv("DATABASE_URL")
print(DATABASE_URL)

# Engine = the road to the database
engine = create_engine(DATABASE_URL)
with engine.connect()as conn:
    version = conn.execute(text("SELECT version()")).scalar()
    print(f"connected to {version.split(",")[0]}")

class Base(DeclarativeBase):
    pass
class student_db(Base):
    __tablename__ = "student_records"
    id     = Column(String,primary_key=True)
    name   = Column(String(50),nullable=False)
    age    = Column(Integer,nullable=False)
    course = Column(String(50),nullable=False)
    marks  = Column(Integer,nullable=False)
    email  = Column(String,unique=True,nullable=False)

Base.metadata.create_all(bind=engine)
print("Table ready...")

SessionLocal = sessionmaker(bind=engine)

db= SessionLocal()

if db.get(student_db, "S001")is None:
    db.add(student_db(id ="S001",
           name   = "Aarav",
           age    = 23,
           course = "python",
           marks  = 70,
           email="arav@gmail.com"))

    db.commit()

aarav=db.get(student_db, "S001")
aarav.course="Django"
db.commit()
print(aarav.marks)
print(aarav.course)
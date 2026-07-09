""""bước 1 link data"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:123456@localhost:3306/data12"

#bước 2 tạo engine cấu hình
engine = create_engine(SQLALCHEMY_DATABASE_URI)

#bước 3 tạo phiên xử lí

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#bước 4 tạo base
Base = declarative_base()

def handle_connect_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
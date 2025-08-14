from sqlalchemy import Column,Integer,String;
from .database import Base;

class User(Base):
    _tableName__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
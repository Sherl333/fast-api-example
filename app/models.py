from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
#SQLAlchemy uses Base to know that these classes(Posts, Users...) represent tables.
from .database import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Posts(Base):
    #table name in the database
    __tablename__ = "posts"

    #Columns in the table
    id = Column(Integer, primary_key=True, nullable=False)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    upload_status= Column(Boolean, default=True)
    ratings= Column(Integer, default=0)
    #automatically inserts the current timestamp
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    owner_id =Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    owner = relationship("Users")

class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, nullable=False)
    email = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

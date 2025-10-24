from sqlalchemy import Table,Column,Integer,String,MetaData,DateTime,func,Enum
from databases import Database
from sqlalchemy.orm import declarative_base



Base = declarative_base()

user_roles_enum = Enum("admin", "user", name="user_roles_enum")

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    role = Column(user_roles_enum, nullable=False, server_default="user")
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String, nullable=False)
    profile_picture = Column(String, nullable=True, default="default.png")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())
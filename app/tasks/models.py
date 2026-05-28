# models.py

from core.database import Base
from sqlalchemy import Boolean, Column, Integer, String,Text,func,DateTime , ForeignKey
from sqlalchemy.orm import relationship

class Task(Base):
    __tablename__ = "tasks"
    
    user_id = Column(Integer,ForeignKey("users.id"))

    id = Column(Integer, primary_key=True)
    title = Column(String)
    description = Column(Text,default="")
    is_done = Column(Boolean,default=False)

    created_at = Column(DateTime,server_default=func.now())
    updated_at = Column(DateTime,server_default=func.now(),server_onupdate=func.now())
    
    # user = relationship("Task",back_populates="tasks",uselist=False)
    user = relationship("UserModel", back_populates="tasks", uselist=False)

    def __repr__(self) -> str:
        return f"Task(id={self.id!r}, title={self.title!r}, is_done={self.is_done!r})"
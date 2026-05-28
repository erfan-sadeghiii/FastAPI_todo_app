from sqlalchemy import Boolean, Column, Integer, String,Text,func,DateTime , ForeignKey
from sqlalchemy.sql import func 
from sqlalchemy.orm import relationship 
import bcrypt
from core.database import Base

class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(250), nullable=False, unique=True)
    password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_date = Column(DateTime, server_default=func.now())
    updated_date = Column(DateTime, server_default=func.now(), server_onupdate=func.now())

    tasks = relationship("Task", back_populates="user")
    tokens = relationship("Token", back_populates="user")  

    def hash_password(self, plain_password: str) -> str:
        """Hashes the given password using bcrypt."""
        password_bytes = plain_password.encode('utf-8')[:72]
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password_bytes, salt).decode('utf-8')

    def verify_password(self, plain_password: str) -> bool:
        """Verifies the given password against the stored hash."""
        password_bytes = plain_password.encode('utf-8')[:72]
        stored_hash_bytes = self.password.encode('utf-8')
        return bcrypt.checkpw(password_bytes, stored_hash_bytes)
    
    def set_password(self, plain_text: str) -> None:
        self.password = self.hash_password(plain_text)



class Token(Base):
    __tablename__ = "tokens"

    id = Column(Integer, primary_key=True, index=True)
    token = Column(String, unique=True)
    expiration = Column(DateTime)
    user_id = Column(Integer, ForeignKey("users.id"))  
    
    # user = relationship("User", back_populates="tokens") 
    user = relationship("UserModel", back_populates="tokens")
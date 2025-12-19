from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from database import Base
class Idea(Base):
    __tablename__ = "ideas"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    status = Column(String, default="Draft")
    created_at = Column(DateTime, default=datetime.utcnow)

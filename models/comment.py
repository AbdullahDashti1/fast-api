from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .base import BaseModel

class CommentModel(BaseModel):
    __tablename__ = "comments" # always make the table name plural

    id = Column(Integer, primary_key=True, index=True) # always for id, this is how it shoud look
    content = Column(String, nullable=False)

    tea_id = Column(Integer, ForeignKey('teas.id'), nullable=False)
    tea = relationship("TeaModel", back_populates="comments")
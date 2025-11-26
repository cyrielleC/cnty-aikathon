from sqlalchemy import Boolean, Column, String, JSON
from database import Base

class Template(Base):
    __tablename__ = "templates"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, index=True)
    query_string = Column(String)
    engine_filters = Column(JSON)
    is_active = Column(Boolean, default=True)
    prompt_instruction = Column(String)

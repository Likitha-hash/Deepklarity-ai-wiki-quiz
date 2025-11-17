from sqlalchemy import Column, Integer, String, Text, JSON
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class WikiQuiz(Base):
    __tablename__ = "wiki_quizzes"
    id = Column(Integer, primary_key=True)
    url = Column(String(500))
    title = Column(String(200))
    summary = Column(Text)
    key_entities = Column(JSON)
    sections = Column(JSON)
    quiz_data = Column(JSON)
    related_topics = Column(JSON)
    raw_html = Column(Text)

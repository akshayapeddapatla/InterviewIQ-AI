"""
Interview Question Model

Stores the randomly selected questions
for every interview session.
"""

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from backend.database import Base


class InterviewQuestion(Base):

    __tablename__ = "interview_questions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    interview_id = Column(
        Integer,
        ForeignKey("interviews.id"),
        nullable=False
    )

    question_id = Column(
        Integer,
        nullable=False
    )

    question_order = Column(
        Integer,
        nullable=False
    )

    topic = Column(
        String(100),
        nullable=False
    )

    difficulty = Column(
        String(20),
        nullable=False
    )

    question = Column(
        String,
        nullable=False
    )

    expected_answer = Column(
        String,
        nullable=False
    )

    interview = relationship(
        "Interview",
        backref="interview_questions"
    )
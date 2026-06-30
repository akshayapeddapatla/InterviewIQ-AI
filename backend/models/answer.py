"""
Answer Database Model
"""

from sqlalchemy import Column
from sqlalchemy import Float
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy.orm import relationship

from backend.database import Base


class Answer(Base):
    """
    Stores every answer submitted by the candidate.
    """

    __tablename__ = "answers"

    id = Column(Integer, primary_key=True, index=True)

    interview_id = Column(
        Integer,
        ForeignKey("interviews.id"),
        nullable=False
    )

    question_id = Column(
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

    user_answer = Column(
        String,
        nullable=False
    )

    similarity_score = Column(
        Float,
        nullable=False
    )

    feedback = Column(
        String(300),
        nullable=False
    )

    interview = relationship(
        "Interview",
        backref="answers"
    )
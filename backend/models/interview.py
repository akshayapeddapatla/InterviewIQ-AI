"""
Interview Database Model
"""

from datetime import datetime

from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import String

from backend.database import Base


class Interview(Base):

    __tablename__ = "interviews"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    candidate_name = Column(
        String(100),
        nullable=False
    )

    role = Column(
        String(100),
        nullable=False
    )

    difficulty = Column(
        String(20),
        nullable=False
    )

    total_questions = Column(
        Integer,
        nullable=False
    )

    current_question = Column(
        Integer,
        default=1
    )

    status = Column(
        String(20),
        default="IN_PROGRESS"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )
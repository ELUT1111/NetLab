"""Pydantic model for quiz questions."""

from pydantic import BaseModel, Field


class QuizQuestion(BaseModel):
    """A single quiz question."""
    q: str
    options: list[str]
    answer: int
    category: str
    explain: str
    difficulty: str = "基础"
    qtype: str = "概念题"
    skills: list[str] = Field(default_factory=list)

from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime
from .user import User
from .project import Project


class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(max_length=255)
    description: Optional[str] = None
    status: str = Field(default="todo")
    priority: str = Field(default="medium")
    due_date: Optional[datetime] = None

    project_id: int = Field(foreign_key="projects.id")
    assigned_to_id: Optional[int] = Field(default=None, foreign_key="users.id")

    project: Project = Relationship(back_populates="tasks")
    assigned_to: Optional[User] = Relationship(back_populates="tasks_assigned")

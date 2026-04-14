from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
from .user import User


class Project(SQLModel, table=True):
    __tablename__ = "projects"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)
    status: str = Field(default="pending")
    start_date: Optional[datetime] = None
    deadline: Optional[datetime] = None
    progress: float = Field(default=0.0, ge=0.0, le=100.0)

    owner_id: int = Field(default=None, foreign_key="users.id")
    owner: Optional[User] = Relationship(back_populates="projects_owned")

    members: List[User] = Relationship(
        back_populates="projects_as_member", link_model="ProjectMember")

    tasks: List["Task"] = Relationship(back_populates="project")

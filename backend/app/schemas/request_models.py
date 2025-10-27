from pydantic import BaseModel
from typing import Dict, Any, List, Optional

class SkillModel(BaseModel):
    skill: str
    level: float

class RequirementModel(BaseModel):
    skill: str
    level: float

class MemberRequestModel(BaseModel):
    name: str
    skills: List[SkillModel]
    availability: float
    workload: float
    experience: int = 0
    seniority: str = "Junior"

class TaskRequestModel(BaseModel):
    title: str
    requirements: List[RequirementModel]
    effort: float
    required_role: Optional[str] = None
    priority: str = "Medium"
    min_experience: int = 0
    project: Optional[str] = None

class ProjectRequestModel(BaseModel):
    name: str
    description: Optional[str] = None
    tasks: List[TaskRequestModel]

class AssignmentRequestModel(BaseModel):
    team_members: List[MemberRequestModel]
    tasks: Optional[List[TaskRequestModel]] = None
    projects: Optional[List[ProjectRequestModel]] = None
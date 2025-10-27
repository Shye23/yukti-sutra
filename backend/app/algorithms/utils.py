from typing import List, Dict, Tuple
from app.models.member import Member
from app.models.task import Task

def validate_members(members: List[Member]) -> Tuple[bool, str]:
    """Validate member data"""
    for member in members:
        if not member.name or not member.name.strip():
            return False, "Member name cannot be empty"
        if member.availability < 0:
            return False, f"Invalid availability for {member.name}"
        if member.workload < 0 or member.workload > 1:
            return False, f"Invalid workload for {member.name}"
        if not member.skills:
            return False, f"Member {member.name} must have at least one skill"
        for skill, level in member.skills.items():
            if level < 0 or level > 5:  # Allow 0-5 scale instead of 0-1
                return False, f"Invalid skill level for {member.name}"
    return True, ""

def validate_tasks(tasks: List[Task]) -> Tuple[bool, str]:
    """Validate task data"""
    for task in tasks:
        if not task.title or not task.title.strip():
            return False, "Task title cannot be empty"
        if task.effort <= 0:
            return False, f"Invalid effort for task {task.title}"
        if not task.requirements:
            return False, f"Task {task.title} must have requirements"
        for skill, level in task.requirements.items():
            if level < 0 or level > 5:  # Allow 0-5 scale instead of 0-1
                return False, f"Invalid requirement for {task.title}"
    return True, ""

def get_all_skills(members: List[Member], tasks: List[Task]) -> set:
    """Extract all unique skills"""
    skills = set()
    for member in members:
        skills.update(member.skills.keys())
    for task in tasks:
        skills.update(task.requirements.keys())
    return skills

def calculate_team_capacity(members: List[Member]) -> float:
    """Calculate total team availability"""
    return sum(m.availability for m in members)

def calculate_total_effort(tasks: List[Task]) -> float:
    """Calculate total effort required"""
    return sum(t.effort for t in tasks)

def check_feasibility(members: List[Member], tasks: List[Task]) -> Dict:
    """Check if assignment is feasible"""
    team_capacity = calculate_team_capacity(members)
    total_effort = calculate_total_effort(tasks)
    
    return {
        "feasible": team_capacity >= total_effort,
        "team_capacity": team_capacity,
        "total_effort": total_effort,
        "utilization": round(total_effort / team_capacity, 2) if team_capacity > 0 else 0
    }
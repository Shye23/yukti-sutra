from typing import List, Optional
from app.models.member import Member
from app.models.task import Task

class AssignmentResult:
    def __init__(self, member: str, task: str, score: float, role: Optional[str] = None, 
                 experience: int = 0, seniority: str = "Junior", project: Optional[str] = None):
        self.member = member
        self.task = task
        self.score = score
        self.role = role
        self.experience = experience
        self.seniority = seniority
        self.project = project
    
    def to_dict(self):
        return {
            "member": self.member,
            "task": self.task,
            "score": round(self.score, 2),
            "role": self.role,
            "experience": self.experience,
            "seniority": self.seniority,
            "project": self.project
        }

def calculate_score(member: Member, task: Task) -> float:
    """Calculate enhanced heuristic score for member-task pair.
    
    Scoring weights:
    - Skill match: 60%
    - Experience match: 30%
    - Availability: 10%
    """
    # 1. Skill match score (using Member's skill_match_score method)
    skill_score = member.skill_match_score(task.requirements)
    
    if skill_score == 0:
        return -1.0  # No matching skills
    
    # 2. Experience match score
    experience_score = 0.0
    if task.min_experience > 0:
        # Normalize: give full credit if experience >= min_experience
        experience_score = min(member.experience / task.min_experience, 1.0)
    else:
        # No minimum requirement, give credit based on general experience
        experience_score = min(member.experience / 5.0, 1.0)  # 5 years = 100%
    
    # 3. Availability score
    if task.effort > 0 and member.availability > 0:
        # Check if member has enough availability
        availability_score = min(member.availability / task.effort, 1.0)
    else:
        availability_score = 0.0
    
    # 4. Workload penalty (reduce score if member is already heavily loaded)
    workload_penalty = member.workload * 0.15
    
    # Weighted final score: 60% skill + 30% experience + 10% availability - workload penalty
    final_score = (skill_score * 0.6) + (experience_score * 0.3) + (availability_score * 0.1) - workload_penalty
    
    return final_score


def meets_task_requirements(member: Member, task: Task) -> bool:
    """Check if member meets basic requirements for a task."""
    # Check minimum experience
    if not member.meets_min_experience(task.min_experience):
        return False
    
    # Check seniority for lead roles
    if task.is_lead_role():
        # Lead roles require at least "Senior" seniority
        if not member.meets_seniority("Senior"):
            return False
    
    # Check if member has availability
    if member.availability < task.effort:
        return False
    
    return True

def assign_tasks(members: List[Member], tasks: List[Task]) -> List[AssignmentResult]:
    """Enhanced greedy assignment algorithm with role-based assignment.
    
    Two-pass approach:
    1. First pass: Assign project lead roles (highest priority)
    2. Second pass: Assign remaining tasks
    
    Uses heuristic scoring with skill match, experience, and availability.
    """
    results = []
    
    # Create working copy of members with all fields
    available_members = [Member(
        name=m.name,
        skills=m.skills.copy(),
        availability=m.availability,
        workload=m.workload,
        experience=m.experience,
        seniority=m.seniority
    ) for m in members]
    
    # Separate tasks into lead roles and other roles
    lead_tasks = [t for t in tasks if t.is_lead_role()]
    other_tasks = [t for t in tasks if not t.is_lead_role()]
    
    # Sort both by priority (High > Medium > Low), then by effort (descending)
    priority_order = {"High": 3, "Medium": 2, "Low": 1}
    lead_tasks.sort(key=lambda t: (priority_order.get(t.priority, 0), t.effort), reverse=True)
    other_tasks.sort(key=lambda t: (priority_order.get(t.priority, 0), t.effort), reverse=True)
    
    # FIRST PASS: Assign project leads
    for task in lead_tasks:
        best_score = -1.0
        best_member_idx = -1
        
        # Find best qualified member for this lead role
        for idx, member in enumerate(available_members):
            # Check if member meets basic requirements
            if not meets_task_requirements(member, task):
                continue
            
            score = calculate_score(member, task)
            
            if score > best_score:
                best_score = score
                best_member_idx = idx
        
        # Assign if valid match found
        if best_member_idx >= 0:
            member = available_members[best_member_idx]
            project_name = getattr(task, 'project', None)
            
            results.append(AssignmentResult(
                member=member.name,
                task=task.title,
                score=best_score,
                role=task.required_role,
                experience=member.experience,
                seniority=member.seniority,
                project=project_name
            ))
            
            # Update member's availability and workload
            member.availability -= task.effort
            member.workload = min(1.0, member.workload + (task.effort / 40.0))
    
    # SECOND PASS: Assign remaining tasks
    for task in other_tasks:
        best_score = -1.0
        best_member_idx = -1
        
        # Find best member for this task
        for idx, member in enumerate(available_members):
            # Check if member meets basic requirements
            if not meets_task_requirements(member, task):
                continue
            
            score = calculate_score(member, task)
            
            if score > best_score:
                best_score = score
                best_member_idx = idx
        
        # Assign if valid match found
        if best_member_idx >= 0:
            member = available_members[best_member_idx]
            project_name = getattr(task, 'project', None)
            
            results.append(AssignmentResult(
                member=member.name,
                task=task.title,
                score=best_score,
                role=task.required_role,
                experience=member.experience,
                seniority=member.seniority,
                project=project_name
            ))
            
            # Update member's availability and workload
            member.availability -= task.effort
            member.workload = min(1.0, member.workload + (task.effort / 40.0))
    
    return results
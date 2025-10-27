from app.models.member import Member
from app.models.task import Task

def skill_match_score(member: Member, task: Task) -> float:
    """Calculate how well member's skills match task requirements"""
    total_score = 0.0
    matched = 0
    
    for skill, required_level in task.requirements.items():
        if skill in member.skills:
            member_level = member.skills[skill]
            if member_level >= required_level:
                total_score += 1.0 + (member_level - required_level) * 0.5
            else:
                total_score += (member_level / required_level) * 0.8
            matched += 1
    
    if matched == 0:
        return 0.0
    
    return total_score / len(task.requirements)

def availability_score(member: Member, task: Task) -> float:
    """Calculate availability compatibility score"""
    if task.effort == 0:
        return 1.0
    
    ratio = member.availability / task.effort
    
    if ratio >= 1.0:
        return 1.0
    elif ratio >= 0.5:
        return ratio * 0.8
    else:
        return 0.0

def workload_penalty(member: Member) -> float:
    """Calculate penalty based on current workload"""
    if member.workload <= 0.3:
        return 0.0
    elif member.workload <= 0.6:
        return (member.workload - 0.3) * 0.5
    else:
        return 0.15 + (member.workload - 0.6) * 0.8

def combined_heuristic(member: Member, task: Task) -> float:
    """Combined heuristic score for assignment"""
    skill = skill_match_score(member, task)
    availability = availability_score(member, task)
    penalty = workload_penalty(member)
    
    score = (skill * 0.6) + (availability * 0.3) - (penalty * 0.1)
    
    return max(0.0, score)
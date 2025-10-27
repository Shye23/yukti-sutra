from app import create_app
from app.algorithms.assignment import assign_tasks, calculate_score, meets_task_requirements
from app.models.member import Member
from app.models.task import Task
import json
import pytest

app = create_app()

def test_lead_assignment_priority():
    """Test that lead roles are assigned first and to qualified senior members."""
    members = [
        Member(name="Junior Dev", skills={"Python": 5, "Leadership": 2}, availability=40, workload=0.0, experience=2, seniority="Junior"),
        Member(name="Senior Lead", skills={"Python": 5, "Leadership": 5}, availability=40, workload=0.0, experience=8, seniority="Lead"),
        Member(name="Mid Dev", skills={"Python": 5, "Leadership": 3}, availability=40, workload=0.0, experience=4, seniority="Mid")
    ]
    
    tasks = [
        Task(title="Project Lead Task", requirements={"Python": 5, "Leadership": 4}, effort=30, 
             required_role="Project Lead", priority="High", min_experience=6, project="Test Project"),
        Task(title="Regular Task", requirements={"Python": 4}, effort=20, 
             required_role="Developer", priority="Medium", min_experience=2, project="Test Project")
    ]
    
    assignments = assign_tasks(members, tasks)
    
    # Find the lead assignment
    lead_assignment = next((a for a in assignments if a.role == "Project Lead"), None)
    
    assert lead_assignment is not None, "Lead task should be assigned"
    assert lead_assignment.member == "Senior Lead", "Lead task should be assigned to most qualified senior member"
    assert lead_assignment.seniority == "Lead", "Lead should have Lead seniority"
    assert lead_assignment.experience >= 6, "Lead should meet minimum experience requirement"

def test_experience_filtering():
    """Test that members are filtered by minimum experience requirement."""
    junior_member = Member(name="Junior", skills={"Python": 5}, availability=40, workload=0.0, experience=1, seniority="Junior")
    senior_member = Member(name="Senior", skills={"Python": 5}, availability=40, workload=0.0, experience=7, seniority="Senior")
    
    high_exp_task = Task(title="Senior Task", requirements={"Python": 4}, effort=30, 
                         required_role="Developer", priority="High", min_experience=5)
    
    # Junior should not meet requirements
    assert not meets_task_requirements(junior_member, high_exp_task), "Junior should not meet 5 year requirement"
    
    # Senior should meet requirements
    assert meets_task_requirements(senior_member, high_exp_task), "Senior should meet 5 year requirement"

def test_seniority_filtering_for_leads():
    """Test that only Senior/Lead members can be assigned to lead roles."""
    junior_member = Member(name="Junior", skills={"Python": 5, "Leadership": 5}, availability=40, workload=0.0, experience=8, seniority="Junior")
    lead_member = Member(name="Lead", skills={"Python": 5, "Leadership": 5}, availability=40, workload=0.0, experience=8, seniority="Lead")
    
    lead_task = Task(title="Project Lead", requirements={"Python": 5, "Leadership": 5}, effort=30, 
                     required_role="Project Lead", priority="High", min_experience=5)
    
    # Junior should not meet requirements even with high experience
    assert not meets_task_requirements(junior_member, lead_task), "Junior should not qualify for lead role"
    
    # Lead should meet requirements
    assert meets_task_requirements(lead_member, lead_task), "Lead member should qualify for lead role"

def test_two_pass_execution():
    """Test that the algorithm assigns leads first, then other tasks."""
    members = [
        Member(name="Lead A", skills={"Python": 5, "Leadership": 5}, availability=40, workload=0.0, experience=8, seniority="Lead"),
        Member(name="Dev B", skills={"Python": 5}, availability=40, workload=0.0, experience=3, seniority="Mid"),
        Member(name="Dev C", skills={"JavaScript": 5}, availability=40, workload=0.0, experience=3, seniority="Mid")
    ]
    
    tasks = [
        Task(title="Regular Task 1", requirements={"Python": 4}, effort=20, 
             required_role="Developer", priority="High", min_experience=2, project="Project 1"),
        Task(title="Lead Task", requirements={"Python": 5, "Leadership": 4}, effort=30, 
             required_role="Project Lead", priority="High", min_experience=6, project="Project 1"),
        Task(title="Regular Task 2", requirements={"JavaScript": 4}, effort=20, 
             required_role="Developer", priority="Medium", min_experience=2, project="Project 1")
    ]
    
    assignments = assign_tasks(members, tasks)
    
    # Lead task should be assigned
    lead_assignment = next((a for a in assignments if "Lead Task" in a.task), None)
    assert lead_assignment is not None, "Lead task should be assigned"
    assert lead_assignment.member == "Lead A", "Lead member should get lead task"
    
    # Other tasks should be assigned to remaining members
    assert len(assignments) == 3, "All tasks should be assigned"

def test_scoring_weights():
    """Test that scoring correctly weights skill match (60%), experience (30%), availability (10%)."""
    member = Member(name="Test", skills={"Python": 5, "SQL": 3}, availability=40, workload=0.0, experience=5, seniority="Mid")
    
    task = Task(title="Test Task", requirements={"Python": 5, "SQL": 3}, effort=20, 
                required_role="Developer", priority="Medium", min_experience=5)
    
    score = calculate_score(member, task)
    
    # Perfect skill match (1.0), perfect experience match (1.0), sufficient availability (1.0)
    # Score = 1.0*0.6 + 1.0*0.3 + 1.0*0.1 - 0.0 = 1.0
    assert score > 0.95, f"Perfect match should score close to 1.0, got {score}"

def test_workload_penalty():
    """Test that existing workload reduces assignment score."""
    low_workload = Member(name="Free", skills={"Python": 5}, availability=40, workload=0.0, experience=5, seniority="Mid")
    high_workload = Member(name="Busy", skills={"Python": 5}, availability=40, workload=0.8, experience=5, seniority="Mid")
    
    task = Task(title="Test", requirements={"Python": 5}, effort=20, 
                required_role="Developer", priority="Medium", min_experience=3)
    
    score_low = calculate_score(low_workload, task)
    score_high = calculate_score(high_workload, task)
    
    assert score_low > score_high, "Member with lower workload should score higher"

def test_project_grouping():
    """Test that assignments maintain project information."""
    members = [
        Member(name="Dev A", skills={"Python": 5}, availability=80, workload=0.0, experience=3, seniority="Mid")
    ]
    
    tasks = [
        Task(title="Task 1", requirements={"Python": 4}, effort=20, 
             required_role="Developer", priority="High", min_experience=2, project="Project Alpha"),
        Task(title="Task 2", requirements={"Python": 4}, effort=20, 
             required_role="Developer", priority="High", min_experience=2, project="Project Beta")
    ]
    
    assignments = assign_tasks(members, tasks)
    
    # Check that project info is preserved
    assert any(a.project == "Project Alpha" for a in assignments), "Project Alpha assignment should exist"
    assert any(a.project == "Project Beta" for a in assignments), "Project Beta assignment should exist"

def test_availability_constraint():
    """Test that members are not assigned tasks beyond their availability."""
    member = Member(name="Dev", skills={"Python": 5}, availability=30, workload=0.0, experience=3, seniority="Mid")
    
    task = Task(title="Big Task", requirements={"Python": 4}, effort=50, 
                required_role="Developer", priority="High", min_experience=2)
    
    assert not meets_task_requirements(member, task), "Task requiring more hours than availability should fail"

def test_member_workload():
    """Test member workload tracking."""
    member = Member(name="Test Member", skills={"Python": 5}, availability=40, workload=0.5, experience=3, seniority="Mid")
    assert member.workload < 1.0, "Workload should be less than 100%"
    assert member.workload >= 0.0, "Workload should be non-negative"

def test_task_requirements():
    """Test task requirements structure."""
    task = Task(title="Test Task", requirements={"Python": 4}, effort=20, 
                required_role="Developer", priority="Medium", min_experience=2)
    assert "Python" in task.requirements, "Requirements should contain skill"
    assert task.effort > 0, "Effort should be positive"
    assert task.priority in ["High", "Medium", "Low"], "Priority should be valid"

def test_task_lead_role_detection():
    """Test is_lead_role() method."""
    lead_task = Task(title="Lead", requirements={"Leadership": 5}, effort=30, 
                     required_role="Project Lead", priority="High", min_experience=5)
    dev_task = Task(title="Dev", requirements={"Python": 4}, effort=20, 
                    required_role="Developer", priority="Medium", min_experience=2)
    
    assert lead_task.is_lead_role(), "Task with 'Lead' in role should be detected"
    assert not dev_task.is_lead_role(), "Regular developer task should not be lead role"

if __name__ == "__main__":
    pytest.main()
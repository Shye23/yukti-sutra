from app.models.member import Member
from app.models.task import Task
import pytest

@pytest.fixture
def member():
    return Member(name="Shweta", skills={"C++": 0.9, "ML": 0.8}, availability=15, workload=0.4)

@pytest.fixture
def task():
    return Task(title="AI Logic", requirements={"ML": 0.9}, effort=10)

def test_member_initialization(member):
    assert member.name == "Shweta"
    assert member.skills == {"C++": 0.9, "ML": 0.8}
    assert member.availability == 15
    assert member.workload == 0.4

def test_task_initialization(task):
    assert task.title == "AI Logic"
    assert task.requirements == {"ML": 0.9}
    assert task.effort == 10

def test_member_skill_proficiency(member):
    assert member.get_skill_proficiency("C++") == 0.9
    assert member.get_skill_proficiency("ML") == 0.8
    assert member.get_skill_proficiency("Python") is None

def test_task_requirement_proficiency(task):
    assert task.get_requirement_proficiency("ML") == 0.9
    assert task.get_requirement_proficiency("C++") is None
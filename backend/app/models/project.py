from typing import List

class Project:
    def __init__(self, name, description, tasks=None):
        self.name = name
        self.description = description
        self.tasks = tasks if tasks is not None else []  # List of Task objects
        self.team = []  # List of assigned members
        self.lead = None  # Project lead member

    def add_task(self, task):
        """Add a task to this project."""
        self.tasks.append(task)

    def set_lead(self, member):
        """Assign a project lead."""
        self.lead = member

    def add_team_member(self, member):
        """Add a team member to this project."""
        if member not in self.team:
            self.team.append(member)

    def get_total_effort(self):
        """Calculate total effort required for all tasks."""
        return sum(task.effort for task in self.tasks)

    def has_lead_task(self):
        """Check if project has any task requiring a lead role."""
        return any(task.is_lead_role() for task in self.tasks)

    def __repr__(self):
        return f"Project(name={self.name}, tasks={len(self.tasks)}, team={len(self.team)})"

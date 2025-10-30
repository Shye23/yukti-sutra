class Task:
    def __init__(self, title, requirements, effort, required_role=None, priority="Medium", min_experience=0, project=None):
        self.title = title
        self.requirements = requirements  # Dictionary of skill -> required proficiency
        self.effort = effort  # Hours required for the task
        self.required_role = required_role  # Optional: "Project Lead", "Developer", "Analyst", etc.
        self.priority = priority  # "High", "Medium", "Low"
        self.min_experience = min_experience  # Minimum years of experience required
        self.project = project  # Optional: Project name this task belongs to

    def is_lead_role(self):
        """Check if this task requires a project lead."""
        return self.required_role and "Lead" in self.required_role

    def get_requirement_proficiency(self, skill):
        """Get the required proficiency level for a specific skill.
        Returns the proficiency value or None if skill not required."""
        return self.requirements.get(skill)

    def __repr__(self):
        return f"Task(title={self.title}, requirements={self.requirements}, effort={self.effort}, role={self.required_role}, priority={self.priority})"
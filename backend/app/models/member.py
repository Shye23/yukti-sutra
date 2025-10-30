class Member:
    def __init__(self, name, skills, availability, workload, experience=0, seniority="Junior"):
        self.name = name
        self.skills = skills  # Dictionary of skill -> proficiency (1-5)
        self.availability = availability  # Hours available
        self.workload = workload  # Current load (0.0 to 1.0)
        self.experience = experience  # Years of experience
        self.seniority = seniority  # Junior, Mid, Senior, Lead

    def skill_match_score(self, required_skills):
        """Calculate how well member's skills match required skills.
        Returns score between 0 and 1."""
        if not required_skills:
            return 0.0
        
        total_score = 0
        total_required = sum(required_skills.values())
        
        for skill, required_level in required_skills.items():
            member_level = self.skills.get(skill, 0)
            total_score += min(member_level, required_level)
        
        return total_score / total_required if total_required > 0 else 0.0

    def meets_min_experience(self, min_experience):
        """Check if member meets minimum experience requirement."""
        return self.experience >= min_experience

    def meets_seniority(self, required_seniority):
        """Check if member meets minimum seniority requirement."""
        seniority_rank = {"Junior": 1, "Mid": 2, "Senior": 3, "Lead": 4}
        member_rank = seniority_rank.get(self.seniority, 0)
        required_rank = seniority_rank.get(required_seniority, 0)
        return member_rank >= required_rank

    def get_skill_proficiency(self, skill):
        """Get the proficiency level for a specific skill.
        Returns the proficiency value or None if skill not found."""
        return self.skills.get(skill)

    def __repr__(self):
        return f"Member(name={self.name}, skills={self.skills}, availability={self.availability}, workload={self.workload}, experience={self.experience}, seniority={self.seniority})"
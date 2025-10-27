class Graph:
    def __init__(self):
        self.adjacency_list = {}

    def add_member(self, skill, member_name, proficiency):
        if skill not in self.adjacency_list:
            self.adjacency_list[skill] = []
        self.adjacency_list[skill].append((member_name, proficiency))

    def get_members_by_skill(self, skill):
        return self.adjacency_list.get(skill, [])

    def __str__(self):
        return str(self.adjacency_list)
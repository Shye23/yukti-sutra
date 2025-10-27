import unittest
from backend.app.algorithms.heuristic import calculate_score

class TestHeuristicFunctions(unittest.TestCase):

    def test_calculate_score(self):
        member_skills = {
            "C++": 0.9,
            "ML": 0.8
        }
        task_requirements = {
            "C++": 0.8,
            "ML": 0.9
        }
        availability_factor = 1.0  # Assume full availability
        workload_penalty = 0.2     # Assume some workload

        score = calculate_score(member_skills, task_requirements, availability_factor, workload_penalty)
        expected_score = (0.9 * 0.8) + (0.8 * 0.9) + availability_factor - workload_penalty
        
        self.assertAlmostEqual(score, expected_score, places=2)

    def test_calculate_score_with_no_skills(self):
        member_skills = {}
        task_requirements = {
            "C++": 0.8
        }
        availability_factor = 1.0
        workload_penalty = 0.0

        score = calculate_score(member_skills, task_requirements, availability_factor, workload_penalty)
        expected_score = availability_factor - workload_penalty
        
        self.assertAlmostEqual(score, expected_score, places=2)

    def test_calculate_score_with_partial_skills(self):
        member_skills = {
            "C++": 0.5
        }
        task_requirements = {
            "C++": 0.8,
            "ML": 0.9
        }
        availability_factor = 0.5
        workload_penalty = 0.1

        score = calculate_score(member_skills, task_requirements, availability_factor, workload_penalty)
        expected_score = (0.5 * 0.8) + (0 * 0.9) + availability_factor - workload_penalty
        
        self.assertAlmostEqual(score, expected_score, places=2)

if __name__ == '__main__':
    unittest.main()
"""
Unit tests for the evaluation module.
Tests accuracy, precision, recall, F1-score calculations and visualizations.
"""

import pytest
import os
import tempfile
from app.algorithms.evaluation import AssignmentEvaluator


def test_evaluation_with_perfect_assignments():
    """Test evaluation with all perfect assignments."""
    
    members = [
        {'name': 'Alice', 'skills': {'Python': 5, 'ML': 4}, 'experience': 5, 'seniority': 'Senior', 'availability': 40, 'workload': 0.5},
        {'name': 'Bob', 'skills': {'Java': 4, 'Spring': 3}, 'experience': 3, 'seniority': 'Mid', 'availability': 35, 'workload': 0.6}
    ]
    
    tasks = [
        {'name': 'ML Model', 'required_skills': {'Python': 4, 'ML': 3}, 'effort': 20, 'min_experience': 3, 'priority': 'High', 'required_role': None, 'project': 'AI'},
        {'name': 'API Dev', 'required_skills': {'Java': 3, 'Spring': 2}, 'effort': 15, 'min_experience': 2, 'priority': 'Medium', 'required_role': None, 'project': 'Backend'}
    ]
    
    assignments = [
        {'member': 'Alice', 'task': 'ML Model', 'score': 0.95, 'project': 'AI'},
        {'member': 'Bob', 'task': 'API Dev', 'score': 0.88, 'project': 'Backend'}
    ]
    
    evaluator = AssignmentEvaluator()
    results = evaluator.evaluate_assignments(assignments, members=members, tasks=tasks)
    
    # Should have perfect or near-perfect metrics since all assignments are qualified
    assert results['accuracy'] == 1.0
    assert results['precision'] == 1.0
    assert results['recall'] == 1.0
    assert results['f1_score'] == 1.0
    assert results['qualified_assignments'] == 2
    assert results['unqualified_assignments'] == 0


def test_evaluation_with_unqualified_assignment():
    """Test evaluation when some assignments are unqualified."""
    
    members = [
        {'name': 'Junior Dev', 'skills': {'Python': 2}, 'experience': 1, 'seniority': 'Junior', 'availability': 40, 'workload': 0.3},
        {'name': 'Senior Dev', 'skills': {'Python': 5, 'ML': 5}, 'experience': 8, 'seniority': 'Senior', 'availability': 40, 'workload': 0.5}
    ]
    
    tasks = [
        {'name': 'Complex ML', 'required_skills': {'Python': 5, 'ML': 4}, 'effort': 30, 'min_experience': 5, 'priority': 'High', 'required_role': None, 'project': 'AI'}
    ]
    
    # Assign junior to complex task (should be unqualified)
    assignments = [
        {'member': 'Junior Dev', 'task': 'Complex ML', 'score': 0.40, 'project': 'AI'}
    ]
    
    evaluator = AssignmentEvaluator()
    results = evaluator.evaluate_assignments(assignments, members=members, tasks=tasks)
    
    # Should detect unqualified assignment
    assert results['qualified_assignments'] == 0
    assert results['unqualified_assignments'] == 1
    assert results['accuracy'] == 0.0
    assert results['precision'] == 0.0


def test_evaluation_with_missed_opportunities():
    """Test when tasks that could be assigned are not assigned."""
    
    members = [
        {'name': 'Alice', 'skills': {'Python': 5}, 'experience': 5, 'seniority': 'Senior', 'availability': 40, 'workload': 0.2},
        {'name': 'Bob', 'skills': {'Java': 4}, 'experience': 3, 'seniority': 'Mid', 'availability': 40, 'workload': 0.3}
    ]
    
    tasks = [
        {'name': 'Python Task', 'required_skills': {'Python': 3}, 'effort': 10, 'min_experience': 2, 'priority': 'High', 'required_role': None, 'project': 'Project A'},
        {'name': 'Java Task', 'required_skills': {'Java': 3}, 'effort': 10, 'min_experience': 2, 'priority': 'Medium', 'required_role': None, 'project': 'Project B'}
    ]
    
    # Only assign one task, leaving the other unassigned
    assignments = [
        {'member': 'Alice', 'task': 'Python Task', 'score': 0.95, 'project': 'Project A'}
    ]
    
    evaluator = AssignmentEvaluator()
    results = evaluator.evaluate_assignments(assignments, members=members, tasks=tasks)
    
    # Should have 1 qualified assignment and 1 missed opportunity
    assert results['qualified_assignments'] == 1
    assert results['missed_opportunities'] == 1
    assert results['recall'] < 1.0  # Recall should be less than perfect


def test_confusion_matrix_generation():
    """Test confusion matrix plot generation."""
    
    members = [
        {'name': 'Alice', 'skills': {'Python': 5}, 'experience': 5, 'seniority': 'Senior', 'availability': 40, 'workload': 0.5}
    ]
    
    tasks = [
        {'name': 'Task 1', 'required_skills': {'Python': 4}, 'effort': 20, 'min_experience': 3, 'priority': 'High', 'required_role': None, 'project': 'AI'}
    ]
    
    assignments = [
        {'member': 'Alice', 'task': 'Task 1', 'score': 0.95, 'project': 'AI'}
    ]
    
    evaluator = AssignmentEvaluator()
    evaluator.evaluate_assignments(assignments, members=members, tasks=tasks)
    
    # Generate confusion matrix in temp directory
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = os.path.join(tmpdir, 'test_confusion_matrix.png')
        result_path = evaluator.generate_confusion_matrix_plot(output_path)
        
        assert os.path.exists(result_path)
        assert result_path == output_path


def test_metrics_heatmap_generation():
    """Test metrics heatmap generation."""
    
    members = [
        {'name': 'Alice', 'skills': {'Python': 5}, 'experience': 5, 'seniority': 'Senior', 'availability': 40, 'workload': 0.5}
    ]
    
    tasks = [
        {'name': 'Task 1', 'required_skills': {'Python': 4}, 'effort': 20, 'min_experience': 3, 'priority': 'High', 'required_role': None, 'project': 'AI'}
    ]
    
    assignments = [
        {'member': 'Alice', 'task': 'Task 1', 'score': 0.95, 'project': 'AI'}
    ]
    
    evaluator = AssignmentEvaluator()
    evaluator.evaluate_assignments(assignments, members=members, tasks=tasks)
    
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = os.path.join(tmpdir, 'test_metrics_heatmap.png')
        result_path = evaluator.generate_metrics_heatmap(output_path)
        
        assert os.path.exists(result_path)


def test_skill_match_heatmap_generation():
    """Test skill match heatmap generation."""
    
    members = [
        {'name': 'Alice', 'skills': {'Python': 5, 'ML': 4}, 'experience': 5, 'seniority': 'Senior', 'availability': 40, 'workload': 0.5},
        {'name': 'Bob', 'skills': {'Java': 4, 'Spring': 3}, 'experience': 3, 'seniority': 'Mid', 'availability': 35, 'workload': 0.6}
    ]
    
    tasks = [
        {'name': 'ML Model', 'required_skills': {'Python': 4, 'ML': 3}, 'effort': 20, 'min_experience': 3, 'priority': 'High', 'required_role': None, 'project': 'AI'},
        {'name': 'API Dev', 'required_skills': {'Java': 3, 'Spring': 2}, 'effort': 15, 'min_experience': 2, 'priority': 'Medium', 'required_role': None, 'project': 'Backend'}
    ]
    
    assignments = [
        {'member': 'Alice', 'task': 'ML Model', 'score': 0.95, 'project': 'AI'},
        {'member': 'Bob', 'task': 'API Dev', 'score': 0.88, 'project': 'Backend'}
    ]
    
    evaluator = AssignmentEvaluator()
    
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = os.path.join(tmpdir, 'test_skill_heatmap.png')
        result_path = evaluator.generate_skill_match_heatmap(
            assignments, members, tasks, output_path
        )
        
        assert os.path.exists(result_path)


def test_comprehensive_report():
    """Test comprehensive report generation."""
    
    members = [
        {'name': 'Alice', 'skills': {'Python': 5, 'ML': 4}, 'experience': 5, 'seniority': 'Senior', 'availability': 40, 'workload': 0.5}
    ]
    
    tasks = [
        {'name': 'ML Model', 'required_skills': {'Python': 4, 'ML': 3}, 'effort': 20, 'min_experience': 3, 'priority': 'High', 'required_role': None, 'project': 'AI'}
    ]
    
    assignments = [
        {'member': 'Alice', 'task': 'ML Model', 'score': 0.95, 'project': 'AI'}
    ]
    
    evaluator = AssignmentEvaluator()
    
    with tempfile.TemporaryDirectory() as tmpdir:
        paths = evaluator.generate_comprehensive_report(
            assignments, members, tasks, tmpdir
        )
        
        # Check that metrics JSON was created
        assert 'metrics_json' in paths
        assert os.path.exists(paths['metrics_json'])


def test_evaluation_with_ground_truth():
    """Test evaluation with known ground truth assignments."""
    
    assignments = [
        {'member': 'Alice', 'task': 'Task 1', 'score': 0.95, 'project': 'AI'},
        {'member': 'Bob', 'task': 'Task 2', 'score': 0.88, 'project': 'Backend'}
    ]
    
    ground_truth = [
        {'member': 'Alice', 'task': 'Task 1', 'score': 1.0, 'project': 'AI'},
        {'member': 'Charlie', 'task': 'Task 2', 'score': 1.0, 'project': 'Backend'}  # Different member
    ]
    
    evaluator = AssignmentEvaluator()
    results = evaluator.evaluate_assignments(assignments, ground_truth=ground_truth)
    
    # Should have 1 correct (Alice-Task1) and 1 incorrect (Bob-Task2 instead of Charlie-Task2)
    assert results['correct_assignments'] == 1
    assert results['incorrect_assignments'] == 1
    assert results['accuracy'] == 0.5  # 1 out of 2 correct


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

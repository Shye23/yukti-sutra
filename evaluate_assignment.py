"""
Evaluation Script for Yukti Sutra Assignment System
Run this script to evaluate assignment performance and generate metrics visualizations.

Usage:
    python evaluate_assignment.py
"""

import json
import os
import sys
from datetime import datetime

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app.algorithms.evaluation import AssignmentEvaluator
from app.algorithms.assignment import assign_tasks
from app.models.member import Member
from app.models.task import Task


def load_sample_data():
    """Load sample employees and tasks from data directory."""
    print("📂 Loading sample data...")
    
    # Load employees
    with open('data/sample_employees.json', 'r', encoding='utf-8') as f:
        employees_data = json.load(f)
    
    # Load tasks
    with open('data/sample_tasks.json', 'r', encoding='utf-8') as f:
        tasks_data = json.load(f)
    
    print(f"   ✓ Loaded {len(employees_data)} employees")
    print(f"   ✓ Loaded {len(tasks_data)} tasks\n")
    
    return employees_data, tasks_data


def convert_to_models(employees_data, tasks_data):
    """Convert JSON data to model objects."""
    print("🔄 Converting data to models...")
    
    # Convert employees to Member objects
    members = []
    for emp in employees_data:
        member = Member(
            name=emp['name'],
            skills=emp['skills'],
            availability=emp['availability'],
            workload=emp['workload'],
            experience=emp['experience'],
            seniority=emp['seniority']
        )
        members.append(member)
    
    # Convert tasks to Task objects
    tasks = []
    for task in tasks_data:
        task_obj = Task(
            title=task['title'],
            requirements=task['requirements'],
            effort=task['effort'],
            required_role=task.get('required_role'),
            priority=task.get('priority', 'Medium'),
            min_experience=task.get('min_experience', 0)
        )
        task_obj.project = task.get('project')
        tasks.append(task_obj)
    
    print(f"   ✓ Created {len(members)} Member objects")
    print(f"   ✓ Created {len(tasks)} Task objects\n")
    
    return members, tasks


def run_assignment(members, tasks):
    """Run the assignment algorithm."""
    print("⚙️  Running assignment algorithm...")
    print(f"   • Algorithm: Two-Pass Greedy")
    print(f"   • Scoring: 60% skills + 30% experience + 10% availability")
    
    assignments = assign_tasks(members, tasks)
    
    print(f"   ✓ Assigned {len(assignments)} tasks\n")
    
    return assignments


def evaluate_and_visualize(assignments, members, tasks):
    """Evaluate assignments and generate visualizations."""
    print("📊 Evaluating assignment quality...")
    
    evaluator = AssignmentEvaluator()
    
    # Convert model objects to dictionaries for evaluation
    members_dict = [
        {
            'name': m.name,
            'skills': m.skills,
            'availability': m.availability,
            'workload': m.workload,
            'experience': m.experience,
            'seniority': m.seniority
        }
        for m in members
    ]
    
    tasks_dict = [
        {
            'name': t.title,
            'required_skills': t.requirements,
            'effort': t.effort,
            'required_role': t.required_role,
            'priority': t.priority,
            'min_experience': t.min_experience,
            'project': getattr(t, 'project', None)
        }
        for t in tasks
    ]
    
    assignments_dict = [
        {
            'member': a.member,
            'task': a.task,
            'score': a.score,
            'project': a.project
        }
        for a in assignments
    ]
    
    # Evaluate
    results = evaluator.evaluate_assignments(
        assignments_dict,
        members=members_dict,
        tasks=tasks_dict
    )
    
    print("   ✓ Evaluation complete\n")
    
    # Print summary
    evaluator.print_summary()
    
    return evaluator, results


def generate_visualizations(evaluator, assignments, members, tasks):
    """Generate all visualization plots."""
    print("🎨 Generating visualizations...")
    
    # Create output directory with timestamp
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_dir = f'evaluation_results_{timestamp}'
    os.makedirs(output_dir, exist_ok=True)
    
    # Convert to dictionaries for visualization
    members_dict = [
        {
            'name': m.name,
            'skills': m.skills,
            'availability': m.availability,
            'workload': m.workload,
            'experience': m.experience,
            'seniority': m.seniority
        }
        for m in members
    ]
    
    tasks_dict = [
        {
            'name': t.title,
            'required_skills': t.requirements,
            'effort': t.effort,
            'required_role': t.required_role,
            'priority': t.priority,
            'min_experience': t.min_experience,
            'project': getattr(t, 'project', None)
        }
        for t in tasks
    ]
    
    assignments_dict = [
        {
            'member': a.member,
            'task': a.task,
            'score': a.score,
            'project': a.project
        }
        for a in assignments
    ]
    
    generated_files = []
    
    # 1. Confusion Matrix
    try:
        path = evaluator.generate_confusion_matrix_plot(
            os.path.join(output_dir, 'confusion_matrix.png'),
            'Assignment Confusion Matrix'
        )
        print(f"   ✓ Confusion matrix saved: {path}")
        generated_files.append(path)
    except Exception as e:
        print(f"   ✗ Error generating confusion matrix: {e}")
    
    # 2. Metrics Heatmap
    try:
        path = evaluator.generate_metrics_heatmap(
            os.path.join(output_dir, 'metrics_heatmap.png'),
            'Performance Metrics Overview'
        )
        print(f"   ✓ Metrics heatmap saved: {path}")
        generated_files.append(path)
    except Exception as e:
        print(f"   ✗ Error generating metrics heatmap: {e}")
    
    # 3. Skill Match Heatmap
    try:
        path = evaluator.generate_skill_match_heatmap(
            assignments_dict,
            members_dict,
            tasks_dict,
            os.path.join(output_dir, 'skill_match_heatmap.png'),
            'Skill Match Quality Heatmap'
        )
        print(f"   ✓ Skill match heatmap saved: {path}")
        generated_files.append(path)
    except Exception as e:
        print(f"   ✗ Error generating skill match heatmap: {e}")
    
    # 4. Save metrics as JSON
    try:
        metrics_path = os.path.join(output_dir, 'metrics.json')
        with open(metrics_path, 'w') as f:
            json.dump(evaluator.results, f, indent=2)
        print(f"   ✓ Metrics JSON saved: {metrics_path}")
        generated_files.append(metrics_path)
    except Exception as e:
        print(f"   ✗ Error saving metrics JSON: {e}")
    
    print(f"\n📁 All results saved to: {output_dir}/\n")
    
    return output_dir, generated_files


def main():
    """Main evaluation workflow."""
    print("\n" + "="*70)
    print("YUKTI SUTRA - ASSIGNMENT EVALUATION".center(70))
    print("="*70 + "\n")
    
    try:
        # Step 1: Load data
        employees_data, tasks_data = load_sample_data()
        
        # Step 2: Convert to models
        members, tasks = convert_to_models(employees_data, tasks_data)
        
        # Step 3: Run assignment
        assignments = run_assignment(members, tasks)
        
        # Step 4: Evaluate
        evaluator, results = evaluate_and_visualize(assignments, members, tasks)
        
        # Step 5: Generate visualizations
        output_dir, files = generate_visualizations(evaluator, assignments, members, tasks)
        
        # Final summary
        print("="*70)
        print("EVALUATION COMPLETE!".center(70))
        print("="*70)
        print(f"\n📊 Key Metrics:")
        print(f"   • Accuracy:  {results['accuracy']:.2%}")
        print(f"   • Precision: {results['precision']:.4f}")
        print(f"   • Recall:    {results['recall']:.4f}")
        print(f"   • F1-Score:  {results['f1_score']:.4f}")
        print(f"\n📂 Output Directory: {output_dir}/")
        print(f"📸 Generated {len(files)} files")
        print("\n" + "="*70 + "\n")
        
    except FileNotFoundError as e:
        print(f"\n❌ Error: Could not find data files.")
        print(f"   Make sure you're running this from the skill_assignment/ directory")
        print(f"   Details: {e}\n")
        sys.exit(1)
    
    except Exception as e:
        print(f"\n❌ Error during evaluation: {e}\n")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

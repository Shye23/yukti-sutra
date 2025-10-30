"""
Evaluation metrics for the task assignment system.
Calculates accuracy, precision, recall, F1-score, and generates confusion matrix and heatmaps.
"""

import numpy as np
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from typing import List, Dict, Tuple, Optional
import os


class AssignmentEvaluator:
    """
    Evaluates the performance of the task assignment algorithm.
    
    Metrics include:
    - Accuracy: Percentage of correctly assigned tasks
    - Precision: Quality of assignments (true positives / predicted positives)
    - Recall: Coverage of suitable assignments (true positives / actual positives)
    - F1-Score: Harmonic mean of precision and recall
    - Confusion Matrix: Visual representation of assignment correctness
    """
    
    def __init__(self):
        self.results = {}
        
    def evaluate_assignments(
        self, 
        assignments: List[Dict], 
        ground_truth: Optional[List[Dict]] = None,
        members: List[Dict] = None,
        tasks: List[Dict] = None
    ) -> Dict:
        """
        Evaluate assignment quality.
        
        Args:
            assignments: List of actual assignments made by the algorithm
            ground_truth: Optional ideal assignments for comparison
            members: List of all team members
            tasks: List of all tasks
            
        Returns:
            Dictionary containing all evaluation metrics
        """
        
        # If no ground truth, use skill-based evaluation
        if ground_truth is None:
            return self._evaluate_skill_based(assignments, members, tasks)
        else:
            return self._evaluate_with_ground_truth(assignments, ground_truth)
    
    def _evaluate_skill_based(
        self, 
        assignments: List[Dict],
        members: List[Dict],
        tasks: List[Dict]
    ) -> Dict:
        """
        Evaluate based on skill matching and requirements fulfillment.
        
        This method evaluates:
        - Whether assigned members meet minimum skill requirements
        - Whether assigned members meet experience requirements
        - Overall assignment quality based on match scores
        """
        
        # Create member and task lookup dictionaries
        member_dict = {m['name']: m for m in members} if members else {}
        task_dict = {t['name']: t for t in tasks} if tasks else {}
        
        true_positives = 0  # Tasks assigned to qualified members
        false_positives = 0  # Tasks assigned to unqualified members
        false_negatives = 0  # Tasks not assigned but could have been
        true_negatives = 0  # Correctly not assigned (used for calculation)
        
        assigned_tasks = set()
        assignment_quality_scores = []
        
        for assignment in assignments:
            member_name = assignment.get('member')
            task_name = assignment.get('task')
            score = assignment.get('score', 0)
            
            assigned_tasks.add(task_name)
            
            if member_name in member_dict and task_name in task_dict:
                member = member_dict[member_name]
                task = task_dict[task_name]
                
                # Check if member meets requirements
                is_qualified = self._check_qualification(member, task)
                
                if is_qualified:
                    true_positives += 1
                    assignment_quality_scores.append(score)
                else:
                    false_positives += 1
        
        # Count tasks that weren't assigned but could have been
        unassigned_tasks = [t for t in tasks if t['name'] not in assigned_tasks]
        for task in unassigned_tasks:
            # Check if any member could have been assigned
            could_assign = any(
                self._check_qualification(m, task) 
                for m in members
            )
            if could_assign:
                false_negatives += 1
        
        # Calculate metrics
        total_assignments = len(assignments)
        total_tasks = len(tasks) if tasks else total_assignments
        
        accuracy = true_positives / total_assignments if total_assignments > 0 else 0
        
        precision = (true_positives / (true_positives + false_positives) 
                    if (true_positives + false_positives) > 0 else 0)
        
        recall = (true_positives / (true_positives + false_negatives) 
                 if (true_positives + false_negatives) > 0 else 0)
        
        f1 = (2 * precision * recall / (precision + recall) 
              if (precision + recall) > 0 else 0)
        
        avg_quality_score = (sum(assignment_quality_scores) / len(assignment_quality_scores) 
                           if assignment_quality_scores else 0)
        
        # Build confusion matrix data
        confusion_data = {
            'true_positive': true_positives,
            'false_positive': false_positives,
            'false_negative': false_negatives,
            'true_negative': true_negatives
        }
        
        self.results = {
            'accuracy': round(accuracy, 4),
            'precision': round(precision, 4),
            'recall': round(recall, 4),
            'f1_score': round(f1, 4),
            'confusion_matrix': confusion_data,
            'total_assignments': total_assignments,
            'qualified_assignments': true_positives,
            'unqualified_assignments': false_positives,
            'missed_opportunities': false_negatives,
            'average_match_score': round(avg_quality_score, 4),
            'assignment_rate': round(len(assigned_tasks) / total_tasks, 4) if total_tasks > 0 else 0
        }
        
        return self.results
    
    def _check_qualification(self, member: Dict, task: Dict) -> bool:
        """
        Check if a member meets all requirements for a task.
        
        Args:
            member: Member dictionary with skills and experience
            task: Task dictionary with requirements
            
        Returns:
            True if member is qualified, False otherwise
        """
        # Check skill requirements
        required_skills = task.get('required_skills', {})
        member_skills = member.get('skills', {})
        
        for skill, required_level in required_skills.items():
            if skill not in member_skills or member_skills[skill] < required_level:
                return False
        
        # Check experience requirement
        min_experience = task.get('min_experience', 0)
        member_experience = member.get('experience', 0)
        
        if member_experience < min_experience:
            return False
        
        # Check role requirement
        required_role = task.get('required_role')
        if required_role:
            member_seniority = member.get('seniority', '')
            # Simple role matching (can be enhanced)
            if required_role.lower() in ['lead', 'project lead']:
                if member_seniority not in ['Lead', 'Senior']:
                    return False
        
        return True
    
    def _evaluate_with_ground_truth(
        self, 
        assignments: List[Dict],
        ground_truth: List[Dict]
    ) -> Dict:
        """
        Evaluate assignments against known ideal assignments.
        
        Args:
            assignments: Actual assignments made
            ground_truth: Ideal assignments
            
        Returns:
            Dictionary with evaluation metrics
        """
        # Create sets for comparison
        actual_pairs = set(
            (a['member'], a['task']) 
            for a in assignments
        )
        
        truth_pairs = set(
            (gt['member'], gt['task']) 
            for gt in ground_truth
        )
        
        true_positives = len(actual_pairs & truth_pairs)
        false_positives = len(actual_pairs - truth_pairs)
        false_negatives = len(truth_pairs - actual_pairs)
        
        # Calculate metrics
        accuracy = true_positives / len(truth_pairs) if truth_pairs else 0
        
        precision = (true_positives / (true_positives + false_positives) 
                    if (true_positives + false_positives) > 0 else 0)
        
        recall = (true_positives / (true_positives + false_negatives) 
                 if (true_positives + false_negatives) > 0 else 0)
        
        f1 = (2 * precision * recall / (precision + recall) 
              if (precision + recall) > 0 else 0)
        
        confusion_data = {
            'true_positive': true_positives,
            'false_positive': false_positives,
            'false_negative': false_negatives,
            'true_negative': 0  # Not applicable in this context
        }
        
        self.results = {
            'accuracy': round(accuracy, 4),
            'precision': round(precision, 4),
            'recall': round(recall, 4),
            'f1_score': round(f1, 4),
            'confusion_matrix': confusion_data,
            'total_assignments': len(assignments),
            'correct_assignments': true_positives,
            'incorrect_assignments': false_positives,
            'missed_assignments': false_negatives
        }
        
        return self.results
    
    def generate_confusion_matrix_plot(
        self, 
        output_path: str = 'confusion_matrix.png',
        title: str = 'Assignment Confusion Matrix'
    ) -> str:
        """
        Generate and save a confusion matrix visualization.
        
        Args:
            output_path: Path to save the plot
            title: Title for the plot
            
        Returns:
            Path to the saved plot
        """
        if not self.results or 'confusion_matrix' not in self.results:
            raise ValueError("No evaluation results available. Run evaluate_assignments first.")
        
        cm_data = self.results['confusion_matrix']
        
        # Create 2x2 confusion matrix
        cm = np.array([
            [cm_data['true_positive'], cm_data['false_positive']],
            [cm_data['false_negative'], cm_data['true_negative']]
        ])
        
        # Create plot
        plt.figure(figsize=(10, 8))
        sns.heatmap(
            cm, 
            annot=True, 
            fmt='d', 
            cmap='Blues',
            xticklabels=['Qualified', 'Not Qualified'],
            yticklabels=['Assigned', 'Not Assigned'],
            cbar_kws={'label': 'Count'}
        )
        
        plt.title(title, fontsize=16, fontweight='bold', pad=20)
        plt.xlabel('Actual Qualification Status', fontsize=12, fontweight='bold')
        plt.ylabel('Assignment Status', fontsize=12, fontweight='bold')
        
        # Add text annotations
        plt.text(0.5, -0.15, f"Accuracy: {self.results['accuracy']:.2%}", 
                ha='center', transform=plt.gca().transAxes, fontsize=11)
        plt.text(0.5, -0.20, f"F1-Score: {self.results['f1_score']:.4f}", 
                ha='center', transform=plt.gca().transAxes, fontsize=11)
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        return output_path
    
    def generate_metrics_heatmap(
        self,
        output_path: str = 'metrics_heatmap.png',
        title: str = 'Assignment Metrics Overview'
    ) -> str:
        """
        Generate a heatmap of all evaluation metrics.
        
        Args:
            output_path: Path to save the plot
            title: Title for the plot
            
        Returns:
            Path to the saved plot
        """
        if not self.results:
            raise ValueError("No evaluation results available. Run evaluate_assignments first.")
        
        # Prepare metrics data
        metrics_data = {
            'Accuracy': [self.results['accuracy']],
            'Precision': [self.results['precision']],
            'Recall': [self.results['recall']],
            'F1-Score': [self.results['f1_score']]
        }
        
        if 'average_match_score' in self.results:
            metrics_data['Avg Match Score'] = [self.results['average_match_score']]
        
        if 'assignment_rate' in self.results:
            metrics_data['Assignment Rate'] = [self.results['assignment_rate']]
        
        df = pd.DataFrame(metrics_data, index=['Value'])
        
        # Create plot
        plt.figure(figsize=(12, 3))
        sns.heatmap(
            df, 
            annot=True, 
            fmt='.4f', 
            cmap='RdYlGn',
            vmin=0, 
            vmax=1,
            cbar_kws={'label': 'Score'},
            linewidths=2,
            linecolor='white'
        )
        
        plt.title(title, fontsize=16, fontweight='bold', pad=20)
        plt.xlabel('Metrics', fontsize=12, fontweight='bold')
        plt.ylabel('')
        plt.yticks([])
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        return output_path
    
    def generate_skill_match_heatmap(
        self,
        assignments: List[Dict],
        members: List[Dict],
        tasks: List[Dict],
        output_path: str = 'skill_match_heatmap.png',
        title: str = 'Skill Match Heatmap'
    ) -> str:
        """
        Generate a heatmap showing skill match quality for each assignment.
        
        Args:
            assignments: List of assignments
            members: List of members
            tasks: List of tasks
            output_path: Path to save the plot
            title: Title for the plot
            
        Returns:
            Path to the saved plot
        """
        # Create member and task lookup
        member_dict = {m['name']: m for m in members}
        task_dict = {t['name']: t for t in tasks}
        
        # Build skill match matrix
        assignment_data = []
        for assignment in assignments:
            member_name = assignment.get('member')
            task_name = assignment.get('task')
            
            if member_name in member_dict and task_name in task_dict:
                member = member_dict[member_name]
                task = task_dict[task_name]
                
                # Calculate skill matches
                required_skills = task.get('required_skills', {})
                member_skills = member.get('skills', {})
                
                for skill, required_level in required_skills.items():
                    member_level = member_skills.get(skill, 0)
                    match_ratio = member_level / required_level if required_level > 0 else 0
                    
                    assignment_data.append({
                        'Assignment': f"{member_name[:15]}...\n→ {task_name[:15]}...",
                        'Skill': skill,
                        'Match Ratio': min(match_ratio, 1.5)  # Cap at 1.5 for visualization
                    })
        
        if not assignment_data:
            raise ValueError("No valid assignments to visualize")
        
        # Create pivot table
        df = pd.DataFrame(assignment_data)
        pivot_table = df.pivot_table(
            values='Match Ratio',
            index='Assignment',
            columns='Skill',
            aggfunc='mean'
        )
        
        # Create plot
        fig_height = max(8, len(pivot_table) * 0.5)
        plt.figure(figsize=(14, fig_height))
        
        sns.heatmap(
            pivot_table,
            annot=True,
            fmt='.2f',
            cmap='RdYlGn',
            vmin=0,
            vmax=1.5,
            cbar_kws={'label': 'Skill Match Ratio (Member/Required)'},
            linewidths=1,
            linecolor='gray'
        )
        
        plt.title(title, fontsize=16, fontweight='bold', pad=20)
        plt.xlabel('Skills', fontsize=12, fontweight='bold')
        plt.ylabel('Assignments', fontsize=12, fontweight='bold')
        plt.xticks(rotation=45, ha='right')
        plt.yticks(rotation=0)
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        return output_path
    
    def generate_comprehensive_report(
        self,
        assignments: List[Dict],
        members: List[Dict],
        tasks: List[Dict],
        output_dir: str = 'evaluation_reports'
    ) -> Dict[str, str]:
        """
        Generate a comprehensive evaluation report with all visualizations.
        
        Args:
            assignments: List of assignments
            members: List of members
            tasks: List of tasks
            output_dir: Directory to save all reports
            
        Returns:
            Dictionary with paths to all generated files
        """
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        # Run evaluation
        self.evaluate_assignments(assignments, members=members, tasks=tasks)
        
        # Generate all visualizations
        paths = {}
        
        try:
            paths['confusion_matrix'] = self.generate_confusion_matrix_plot(
                os.path.join(output_dir, 'confusion_matrix.png')
            )
        except Exception as e:
            print(f"Warning: Could not generate confusion matrix: {e}")
        
        try:
            paths['metrics_heatmap'] = self.generate_metrics_heatmap(
                os.path.join(output_dir, 'metrics_heatmap.png')
            )
        except Exception as e:
            print(f"Warning: Could not generate metrics heatmap: {e}")
        
        try:
            paths['skill_match_heatmap'] = self.generate_skill_match_heatmap(
                assignments, members, tasks,
                os.path.join(output_dir, 'skill_match_heatmap.png')
            )
        except Exception as e:
            print(f"Warning: Could not generate skill match heatmap: {e}")
        
        # Save metrics to JSON
        import json
        metrics_path = os.path.join(output_dir, 'metrics.json')
        with open(metrics_path, 'w') as f:
            json.dump(self.results, f, indent=2)
        paths['metrics_json'] = metrics_path
        
        return paths
    
    def print_summary(self):
        """Print a formatted summary of evaluation results."""
        if not self.results:
            print("No evaluation results available.")
            return
        
        print("\n" + "="*60)
        print("ASSIGNMENT EVALUATION SUMMARY".center(60))
        print("="*60)
        
        print(f"\n📊 Performance Metrics:")
        print(f"  • Accuracy:   {self.results['accuracy']:.2%}")
        print(f"  • Precision:  {self.results['precision']:.4f}")
        print(f"  • Recall:     {self.results['recall']:.4f}")
        print(f"  • F1-Score:   {self.results['f1_score']:.4f}")
        
        if 'average_match_score' in self.results:
            print(f"  • Avg Match:  {self.results['average_match_score']:.4f}")
        
        if 'assignment_rate' in self.results:
            print(f"  • Coverage:   {self.results['assignment_rate']:.2%}")
        
        print(f"\n📈 Assignment Statistics:")
        print(f"  • Total Assignments: {self.results['total_assignments']}")
        
        if 'qualified_assignments' in self.results:
            print(f"  • Qualified:   {self.results['qualified_assignments']}")
            print(f"  • Unqualified: {self.results['unqualified_assignments']}")
            print(f"  • Missed:      {self.results['missed_opportunities']}")
        
        print("\n" + "="*60 + "\n")

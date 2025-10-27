from flask import Blueprint, request, jsonify
from app.models.member import Member
from app.models.task import Task
from app.models.project import Project
from app.algorithms.assignment import assign_tasks
from app.algorithms.utils import validate_members, validate_tasks, check_feasibility

bp = Blueprint('api', __name__, url_prefix='/api')


def group_assignments_by_project(assignments):
    """Group assignment results by project with lead and team structure."""
    projects = {}
    
    for assignment in assignments:
        project_name = assignment.project or "Unassigned"
        
        if project_name not in projects:
            projects[project_name] = {
                "project_name": project_name,
                "lead": None,
                "team": []
            }
        
        assignment_dict = assignment.to_dict()
        
        # Check if this is a lead role
        if assignment.role and "Lead" in assignment.role:
            projects[project_name]["lead"] = assignment_dict
        else:
            projects[project_name]["team"].append(assignment_dict)
    
    return list(projects.values())


@bp.route('/assign', methods=['POST'])
def assign():
    """Main endpoint for task assignment with project support"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        # Parse members with new fields
        members_data = data.get('team_members', [])
        members = []
        for m in members_data:
            # Convert skills list to dict
            skills_dict = {}
            if isinstance(m.get('skills'), list):
                for skill_item in m['skills']:
                    skills_dict[skill_item['skill']] = skill_item['level']
            else:
                skills_dict = m.get('skills', {})
            
            member = Member(
                name=m['name'],
                skills=skills_dict,
                availability=m['availability'],
                workload=m['workload'],
                experience=m.get('experience', 0),
                seniority=m.get('seniority', 'Junior')
            )
            members.append(member)
        
        # Parse tasks - can come from 'tasks' or 'projects'
        tasks = []
        if 'projects' in data and data['projects']:
            # Extract tasks from projects
            for project_data in data['projects']:
                project_name = project_data['name']
                for task_data in project_data.get('tasks', []):
                    # Convert requirements list to dict
                    reqs_dict = {}
                    if isinstance(task_data.get('requirements'), list):
                        for req_item in task_data['requirements']:
                            reqs_dict[req_item['skill']] = req_item['level']
                    else:
                        reqs_dict = task_data.get('requirements', {})
                    
                    task = Task(
                        title=task_data['title'],
                        requirements=reqs_dict,
                        effort=task_data['effort'],
                        required_role=task_data.get('required_role'),
                        priority=task_data.get('priority', 'Medium'),
                        min_experience=task_data.get('min_experience', 0)
                    )
                    task.project = project_name  # Attach project name
                    tasks.append(task)
        elif 'tasks' in data:
            # Direct tasks list
            for task_data in data['tasks']:
                reqs_dict = {}
                if isinstance(task_data.get('requirements'), list):
                    for req_item in task_data['requirements']:
                        reqs_dict[req_item['skill']] = req_item['level']
                else:
                    reqs_dict = task_data.get('requirements', {})
                
                task = Task(
                    title=task_data['title'],
                    requirements=reqs_dict,
                    effort=task_data['effort'],
                    required_role=task_data.get('required_role'),
                    priority=task_data.get('priority', 'Medium'),
                    min_experience=task_data.get('min_experience', 0)
                )
                task.project = task_data.get('project')
                tasks.append(task)
        
        if not tasks:
            return jsonify({"error": "No tasks provided"}), 400
        
        # Validate
        valid_members, msg = validate_members(members)
        if not valid_members:
            return jsonify({"error": f"Invalid members: {msg}"}), 400
        
        valid_tasks, msg = validate_tasks(tasks)
        if not valid_tasks:
            return jsonify({"error": f"Invalid tasks: {msg}"}), 400
        
        # Check feasibility
        feasibility = check_feasibility(members, tasks)
        
        # Run assignment algorithm
        assignments = assign_tasks(members, tasks)
        
        # Group by project
        projects_with_teams = group_assignments_by_project(assignments)
        
        # Return results
        return jsonify({
            "projects": projects_with_teams,
            "assignments": [a.to_dict() for a in assignments],
            "feasibility": feasibility,
            "total_assigned": len(assignments),
            "total_tasks": len(tasks)
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "skill-assignment-api"})

@bp.route('/sample-data', methods=['GET'])
def get_sample_data():
    """Serve sample employee and task data for demonstration"""
    import json
    import os
    
    try:
        # Get the data directory path
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        data_dir = os.path.join(base_dir, '..', 'data')
        
        # Load sample employees
        employees_path = os.path.join(data_dir, 'sample_employees.json')
        with open(employees_path, 'r', encoding='utf-8') as f:
            employees = json.load(f)
        
        # Load sample tasks
        tasks_path = os.path.join(data_dir, 'sample_tasks.json')
        with open(tasks_path, 'r', encoding='utf-8') as f:
            tasks = json.load(f)
        
        return jsonify({
            "employees": employees,
            "tasks": tasks
        })
    
    except Exception as e:
        return jsonify({"error": f"Failed to load sample data: {str(e)}"}), 500
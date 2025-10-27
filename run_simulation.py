#!/usr/bin/env python3
"""Simple CLI to run the enhanced role-based assigner using sample datasets.

Usage:
  python run_simulation.py

This script loads sample employees and tasks, converts them to the enhanced
data models (with experience, seniority, roles), and runs the two-pass greedy
assignment algorithm.
"""

import os
import sys
import json

# Add backend directory to path to import models and algorithm
BASE = os.path.dirname(__file__)
BACKEND = os.path.join(BASE, 'backend')
sys.path.insert(0, BACKEND)

from app.models.member import Member
from app.models.task import Task
from app.algorithms.assignment import assign_tasks

EMP_FILE = os.path.join(BASE, 'data', 'sample_employees.json')
TASK_FILE = os.path.join(BASE, 'data', 'sample_tasks.json')

if not os.path.exists(EMP_FILE) or not os.path.exists(TASK_FILE):
    print('Sample data files not found in skill_assignment/data. Expected:')
    print('  ', EMP_FILE)
    print('  ', TASK_FILE)
    sys.exit(1)

# Load JSON data
with open(EMP_FILE, 'r', encoding='utf-8') as f:
    employees_data = json.load(f)

with open(TASK_FILE, 'r', encoding='utf-8') as f:
    tasks_data = json.load(f)

# Convert to enhanced data models
members = []
for emp in employees_data:
    members.append(Member(
        name=emp.get('name'),
        skills=emp.get('skills', {}),
        availability=emp.get('availability', 40),
        workload=emp.get('workload', 0.0),
        experience=emp.get('experience', 0),
        seniority=emp.get('seniority', 'Junior')
    ))

tasks = []
for task_data in tasks_data:
    tasks.append(Task(
        title=task_data.get('title'),
        requirements=task_data.get('requirements', {}),
        effort=task_data.get('effort', 0),
        required_role=task_data.get('required_role'),
        priority=task_data.get('priority', 'Medium'),
        min_experience=task_data.get('min_experience', 0),
        project=task_data.get('project')
    ))

print('\n' + '='*80)
print('ROLE-BASED TASK ASSIGNMENT SIMULATION')
print('='*80)
print(f'\nDataset: {len(members)} members, {len(tasks)} tasks')

# Group tasks by project for display
projects = {}
for task in tasks:
    proj = task.project or "Unassigned"
    if proj not in projects:
        projects[proj] = []
    projects[proj].append(task)

print(f'Projects: {len(projects)}')
for proj_name, proj_tasks in projects.items():
    lead_count = sum(1 for t in proj_tasks if t.is_lead_role())
    print(f'  - {proj_name}: {len(proj_tasks)} tasks ({lead_count} lead role{"s" if lead_count != 1 else ""})')

# Run enhanced assignment algorithm
print('\nRunning two-pass greedy assignment algorithm...')
print('  Pass 1: Assigning project leads')
print('  Pass 2: Assigning team members')

assignments = assign_tasks(members, tasks)

# Display results grouped by project
print('\n' + '='*80)
print('ASSIGNMENT RESULTS')
print('='*80)

# Group assignments by project
assignment_by_project = {}
for assignment in assignments:
    proj = assignment.project or "Unassigned"
    if proj not in assignment_by_project:
        assignment_by_project[proj] = {'lead': None, 'team': []}
    
    if assignment.role and 'Lead' in assignment.role:
        assignment_by_project[proj]['lead'] = assignment
    else:
        assignment_by_project[proj]['team'].append(assignment)

# Display each project
for proj_name in sorted(assignment_by_project.keys()):
    proj_assignments = assignment_by_project[proj_name]
    
    print(f'\n📋 PROJECT: {proj_name}')
    print('-' * 80)
    
    # Display lead
    if proj_assignments['lead']:
        lead = proj_assignments['lead']
        print(f'  👑 PROJECT LEAD:')
        print(f'     Member: {lead.member} ({lead.seniority}, {lead.experience} years)')
        print(f'     Task: {lead.task}')
        print(f'     Role: {lead.role}')
        print(f'     Match Score: {lead.score:.2f}')
        print()
    
    # Display team
    if proj_assignments['team']:
        print(f'  👥 TEAM MEMBERS:')
        for i, assignment in enumerate(proj_assignments['team'], 1):
            print(f'     {i}. {assignment.member} ({assignment.seniority}, {assignment.experience} years)')
            print(f'        Task: {assignment.task}')
            print(f'        Role: {assignment.role}')
            print(f'        Match Score: {assignment.score:.2f}')

# Summary statistics
print('\n' + '='*80)
print('SUMMARY')
print('='*80)
print(f'Total assignments made: {len(assignments)} / {len(tasks)} tasks')
print(f'Unassigned tasks: {len(tasks) - len(assignments)}')

avg_score = sum(a.score for a in assignments) / len(assignments) if assignments else 0
print(f'Average match score: {avg_score:.2f}')

# Count by seniority
seniority_counts = {}
for assignment in assignments:
    seniority_counts[assignment.seniority] = seniority_counts.get(assignment.seniority, 0) + 1

print(f'\nAssignments by seniority:')
for seniority in ['Lead', 'Senior', 'Mid', 'Junior']:
    count = seniority_counts.get(seniority, 0)
    print(f'  {seniority}: {count}')

print('\n' + '='*80)
print('Done!')
print('='*80)

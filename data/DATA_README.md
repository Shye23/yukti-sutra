This folder contains sample datasets to simulate the assignment process.

Files:
- `sample_employees.json`: array of employee objects with fields:
  - `id` (int)
  - `name` (string)
  - `skills` (object): mapping skill name -> level (1-5)
  - `availability` (hours available)
  - `workload` (current workload fraction 0-1)

- `sample_tasks.json`: array of task objects with fields:
  - `task_id` (string)
  - `task_name` (string)
  - `required_skills` (object): mapping skill name -> required level (1-5)
  - `effort_estimate` (hours)

Usage examples:
- Use these files as input to the backend assigner service. Example Python snippet:

```python
import json
from app.services.assigner import assign_tasks

with open('skill_assignment/data/sample_employees.json') as f:
    members = json.load(f)
with open('skill_assignment/data/sample_tasks.json') as f:
    tasks = json.load(f)

assignments = assign_tasks(members, tasks)
print(assignments)
```

Notes:
- The datasets are intentionally small and human-readable; you can expand them for testing.

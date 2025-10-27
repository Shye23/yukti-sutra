// Global state
let members = [];
let tasks = [];
let assignments = [];
let projects = [];
let currentPage = 'home';

// Load data from localStorage on startup
function loadFromStorage() {
  const savedMembers = localStorage.getItem('members');
  const savedTasks = localStorage.getItem('tasks');
  
  if (savedMembers) {
    members = JSON.parse(savedMembers);
  }
  
  if (savedTasks) {
    tasks = JSON.parse(savedTasks);
  }
}

// Save data to localStorage
function saveToStorage() {
  localStorage.setItem('members', JSON.stringify(members));
  localStorage.setItem('tasks', JSON.stringify(tasks));
}

// Navigation
function navigateTo(page) {
  currentPage = page;
  const content = document.getElementById('app-content');
  
  // Update active nav link
  document.querySelectorAll('.nav-link').forEach(link => {
    link.classList.remove('active');
  });
  
  content.classList.add('fade-in');
  
  switch(page) {
    case 'home':
      content.innerHTML = renderHomePage();
      break;
    case 'add-member':
      content.innerHTML = renderAddMemberPage();
      initAddMemberForm();
      break;
    case 'add-task':
      content.innerHTML = renderAddTaskPage();
      initAddTaskForm();
      break;
    case 'view-members':
      content.innerHTML = renderViewMembersPage();
      break;
    case 'view-tasks':
      content.innerHTML = renderViewTasksPage();
      break;
    case 'results':
      content.innerHTML = renderResultsPage();
      break;
  }
  
  // Scroll to top
  window.scrollTo(0, 0);
}

// ===== PAGE RENDERERS =====

function renderHomePage() {
  const memberCount = members.length;
  const taskCount = tasks.length;
  
  return `
    <div class="hero-section">
      <div class="container">
        <h1><i class="bi bi-diagram-3-fill me-3"></i>Yukti Sutra</h1>
        <p class="mb-4">An AI-powered system that intelligently assigns project roles based on member skills, experience, workload, and availability.</p>
        <button class="btn btn-light btn-lg" onclick="loadSampleData()">
          <i class="bi bi-download me-2"></i>Load Demo Data
        </button>
      </div>
    </div>
    
    <div class="container">
      <!-- Stats -->
      <div class="row g-4 mb-5">
        <div class="col-md-6">
          <div class="card border-0 shadow-sm" style="border-left: 4px solid #667eea !important; border-radius: 12px;">
            <div class="card-body p-4">
              <div class="d-flex align-items-center">
                <div class="feature-icon" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;">
                  <i class="bi bi-people-fill"></i>
                </div>
                <div class="ms-3">
                  <h3 class="mb-0">${memberCount}</h3>
                  <p class="text-muted mb-0">Team Members</p>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="col-md-6">
          <div class="card border-0 shadow-sm" style="border-left: 4px solid #10b981 !important; border-radius: 12px;">
            <div class="card-body p-4">
              <div class="d-flex align-items-center">
                <div class="feature-icon" style="background: #10b981; color: white;">
                  <i class="bi bi-list-check"></i>
                </div>
                <div class="ms-3">
                  <h3 class="mb-0">${taskCount}</h3>
                  <p class="text-muted mb-0">Tasks Defined</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      
      <!-- Feature Cards -->
      <div class="page-header text-center">
        <h2>Features</h2>
        <p>Quick access to all system features</p>
      </div>
      
      <div class="row g-4 mb-5">
        <div class="col-md-6 col-lg-4">
          <div class="card feature-card shadow-sm">
            <div class="card-body text-center p-4">
              <div class="feature-icon mx-auto" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;">
                <i class="bi bi-person-plus-fill"></i>
              </div>
              <h5 class="card-title">Add Member</h5>
              <p class="text-muted">Register new team members with their skills, experience, and availability.</p>
              <button class="btn btn-primary" onclick="navigateTo('add-member')">
                Go to Add Member <i class="bi bi-arrow-right ms-2"></i>
              </button>
            </div>
          </div>
        </div>
        
        <div class="col-md-6 col-lg-4">
          <div class="card feature-card shadow-sm">
            <div class="card-body text-center p-4">
              <div class="feature-icon mx-auto" style="background: #10b981; color: white;">
                <i class="bi bi-plus-circle-fill"></i>
              </div>
              <h5 class="card-title">Add Task</h5>
              <p class="text-muted">Define tasks with required skills, effort estimates, and priority levels.</p>
              <button class="btn btn-success" onclick="navigateTo('add-task')">
                Go to Add Task <i class="bi bi-arrow-right ms-2"></i>
              </button>
            </div>
          </div>
        </div>
        
        <div class="col-md-6 col-lg-4">
          <div class="card feature-card shadow-sm">
            <div class="card-body text-center p-4">
              <div class="feature-icon mx-auto" style="background: #3b82f6; color: white;">
                <i class="bi bi-people"></i>
              </div>
              <h5 class="card-title">View Members</h5>
              <p class="text-muted">Browse all registered team members and their capabilities.</p>
              <button class="btn btn-info" onclick="navigateTo('view-members')">
                View Members <i class="bi bi-arrow-right ms-2"></i>
              </button>
            </div>
          </div>
        </div>
        
        <div class="col-md-6 col-lg-4">
          <div class="card feature-card shadow-sm">
            <div class="card-body text-center p-4">
              <div class="feature-icon mx-auto" style="background: #f59e0b; color: white;">
                <i class="bi bi-list-task"></i>
              </div>
              <h5 class="card-title">View Tasks</h5>
              <p class="text-muted">See all defined tasks with their requirements and status.</p>
              <button class="btn btn-warning" onclick="navigateTo('view-tasks')">
                View Tasks <i class="bi bi-arrow-right ms-2"></i>
              </button>
            </div>
          </div>
        </div>
        
        <div class="col-md-6 col-lg-4">
          <div class="card feature-card shadow-sm">
            <div class="card-body text-center p-4">
              <div class="feature-icon mx-auto" style="background: #ef4444; color: white;">
                <i class="bi bi-diagram-3-fill"></i>
              </div>
              <h5 class="card-title">Run Assignment</h5>
              <p class="text-muted">Execute the intelligent assignment algorithm and view results.</p>
              <button class="btn btn-danger" onclick="navigateTo('results')">
                View Results <i class="bi bi-arrow-right ms-2"></i>
              </button>
            </div>
          </div>
        </div>
        
        <div class="col-md-6 col-lg-4">
          <div class="card feature-card shadow-sm">
            <div class="card-body text-center p-4">
              <div class="feature-icon mx-auto" style="background: #6c757d; color: white;">
                <i class="bi bi-download"></i>
              </div>
              <h5 class="card-title">Export Data</h5>
              <p class="text-muted">Download assignment results as JSON for further analysis.</p>
              <button class="btn btn-secondary" onclick="exportJSON()">
                Export JSON <i class="bi bi-download ms-2"></i>
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  `;
}

function renderAddMemberPage() {
  return `
    <div class="container">
      <div class="page-header text-center">
        <h2><i class="bi bi-person-plus-fill me-2"></i>Add Team Member</h2>
        <p>Register a new team member with their skills and availability</p>
      </div>
      
      <div class="form-card">
        <form id="memberForm">
          <div class="mb-3">
            <label class="form-label fw-semibold" for="mName">Full Name</label>
            <input class="form-control" type="text" id="mName" placeholder="Enter member name" required>
          </div>
          
          <div class="row g-3 mb-3">
            <div class="col-md-6">
              <label class="form-label fw-semibold" for="mAvail">Availability (hours/week)</label>
              <input class="form-control" type="number" id="mAvail" min="0" max="168" value="40" required>
            </div>
            <div class="col-md-6">
              <label class="form-label fw-semibold" for="mWork">Current Workload</label>
              <div class="d-flex gap-2 align-items-center">
                <input class="form-range flex-grow-1" type="range" id="mWork" min="0" max="1" step="0.01" value="0">
                <span id="mWorkVal" class="badge bg-secondary" style="min-width: 60px;">0%</span>
              </div>
            </div>
          </div>
          
          <div class="row g-3 mb-3">
            <div class="col-md-6">
              <label class="form-label fw-semibold" for="mExperience">Experience (years)</label>
              <input class="form-control" type="number" id="mExperience" min="0" max="50" value="0" required>
            </div>
            <div class="col-md-6">
              <label class="form-label fw-semibold" for="mSeniority">Seniority Level</label>
              <select class="form-select" id="mSeniority" required>
                <option value="Junior">Junior</option>
                <option value="Mid">Mid-Level</option>
                <option value="Senior">Senior</option>
                <option value="Lead">Lead</option>
              </select>
            </div>
          </div>
          
          <div class="mb-3">
            <div class="d-flex justify-content-between align-items-center mb-2">
              <label class="form-label fw-semibold mb-0">Skills</label>
              <button type="button" class="btn btn-sm btn-outline-primary" onclick="addSkillRow()">
                <i class="bi bi-plus-circle me-1"></i>Add Skill
              </button>
            </div>
            <div id="skillRows"></div>
          </div>
          
          <div class="d-grid gap-2">
            <button class="btn btn-primary btn-lg" type="submit">
              <i class="bi bi-check-circle me-2"></i>Add Member
            </button>
            <button class="btn btn-outline-secondary" type="button" onclick="navigateTo('home')">
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  `;
}

function renderAddTaskPage() {
  return `
    <div class="container">
      <div class="page-header text-center">
        <h2><i class="bi bi-plus-circle-fill me-2"></i>Add New Task</h2>
        <p>Define a new task with requirements and specifications</p>
      </div>
      
      <div class="form-card">
        <form id="taskForm">
          <div class="mb-3">
            <label class="form-label fw-semibold" for="tTitle">Task Title</label>
            <input class="form-control" type="text" id="tTitle" placeholder="Enter task title" required>
          </div>
          
          <div class="row g-3 mb-3">
            <div class="col-md-6">
              <label class="form-label fw-semibold" for="tEffort">Effort (hours)</label>
              <input class="form-control" type="number" id="tEffort" min="0" value="8" required>
            </div>
            <div class="col-md-6">
              <label class="form-label fw-semibold" for="tPriority">Priority</label>
              <select class="form-select" id="tPriority">
                <option value="Low">Low</option>
                <option value="Medium" selected>Medium</option>
                <option value="High">High</option>
              </select>
            </div>
          </div>
          
          <div class="row g-3 mb-3">
            <div class="col-md-6">
              <label class="form-label fw-semibold" for="tRole">Required Role</label>
              <input class="form-control" type="text" id="tRole" placeholder="e.g., Developer, Lead">
            </div>
            <div class="col-md-6">
              <label class="form-label fw-semibold" for="tMinExp">Min. Experience (years)</label>
              <input class="form-control" type="number" id="tMinExp" min="0" value="0">
            </div>
          </div>
          
          <div class="mb-3">
            <label class="form-label fw-semibold" for="tProject">Project Name (optional)</label>
            <input class="form-control" type="text" id="tProject" placeholder="e.g., Sales Analysis Model">
          </div>
          
          <div class="mb-3">
            <div class="d-flex justify-content-between align-items-center mb-2">
              <label class="form-label fw-semibold mb-0">Required Skills</label>
              <button type="button" class="btn btn-sm btn-outline-success" onclick="addReqRow()">
                <i class="bi bi-plus-circle me-1"></i>Add Requirement
              </button>
            </div>
            <div id="reqRows"></div>
          </div>
          
          <div class="d-grid gap-2">
            <button class="btn btn-success btn-lg" type="submit">
              <i class="bi bi-check-circle me-2"></i>Add Task
            </button>
            <button class="btn btn-outline-secondary" type="button" onclick="navigateTo('home')">
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  `;
}

// Continue in next message due to length...

function renderViewMembersPage() {
  if (members.length === 0) {
    return `
      <div class="container">
        <div class="page-header text-center">
          <h2><i class="bi bi-people me-2"></i>Team Members</h2>
          <p>Browse all registered team members</p>
        </div>
        <div class="text-center py-5">
          <i class="bi bi-people" style="font-size: 4rem; color: #ddd;"></i>
          <h4 class="mt-3 text-muted">No members yet</h4>
          <p class="text-muted">Add team members to get started</p>
          <button class="btn btn-primary mt-3" onclick="navigateTo('add-member')">
            <i class="bi bi-person-plus me-2"></i>Add Member
          </button>
        </div>
      </div>
    `;
  }
  
  const memberCards = members.map((m, idx) => {
    const skillBadges = Object.entries(m.skills)
      .map(([skill, level]) => `<span class="skill-badge">${skill}: ${level}</span>`)
      .join(' ');
    
    const seniorityClass = m.seniority === 'Lead' ? 'bg-danger' : 
                          m.seniority === 'Senior' ? 'bg-warning' : 
                          m.seniority === 'Mid' ? 'bg-info' : 'bg-secondary';
    
    return `
      <div class="col-md-6 col-lg-4">
        <div class="card member-card shadow-sm h-100">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-start mb-3">
              <h5 class="card-title mb-0">${m.name}</h5>
              <button class="btn btn-sm btn-outline-danger" onclick="deleteMember(${idx})">
                <i class="bi bi-trash"></i>
              </button>
            </div>
            <div class="mb-2">
              <span class="badge ${seniorityClass}">${m.seniority || 'N/A'}</span>
              <span class="badge bg-light text-dark">${m.experience || 0} years</span>
            </div>
            <div class="mb-3">
              ${skillBadges}
            </div>
            <div class="d-flex justify-content-between text-muted small">
              <span><i class="bi bi-clock me-1"></i>${m.availability}h available</span>
              <span><i class="bi bi-activity me-1"></i>${(m.workload * 100).toFixed(0)}% workload</span>
            </div>
          </div>
        </div>
      </div>
    `;
  }).join('');
  
  return `
    <div class="container">
      <div class="page-header">
        <div class="d-flex justify-content-between align-items-center">
          <div>
            <h2><i class="bi bi-people me-2"></i>Team Members</h2>
            <p class="mb-0">Browse and manage all registered team members</p>
          </div>
          <button class="btn btn-primary" onclick="navigateTo('add-member')">
            <i class="bi bi-person-plus me-2"></i>Add Member
          </button>
        </div>
      </div>
      <div class="row g-4">
        ${memberCards}
      </div>
    </div>
  `;
}

function renderViewTasksPage() {
  if (tasks.length === 0) {
    return `
      <div class="container">
        <div class="page-header text-center">
          <h2><i class="bi bi-list-task me-2"></i>Tasks</h2>
          <p>Browse all defined tasks</p>
        </div>
        <div class="text-center py-5">
          <i class="bi bi-list-task" style="font-size: 4rem; color: #ddd;"></i>
          <h4 class="mt-3 text-muted">No tasks yet</h4>
          <p class="text-muted">Define tasks to assign to team members</p>
          <button class="btn btn-success mt-3" onclick="navigateTo('add-task')">
            <i class="bi bi-plus-circle me-2"></i>Add Task
          </button>
        </div>
      </div>
    `;
  }
  
  const taskCards = tasks.map((t, idx) => {
    const reqBadges = Object.entries(t.required_skills)
      .map(([skill, level]) => `<span class="skill-badge">${skill}: ${level}</span>`)
      .join(' ');
    
    const priorityClass = t.priority === 'High' ? 'danger' : t.priority === 'Medium' ? 'warning' : 'secondary';
    
    return `
      <div class="col-md-6 col-lg-4">
        <div class="card task-card shadow-sm h-100">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-start mb-3">
              <h5 class="card-title mb-0">${t.name}</h5>
              <button class="btn btn-sm btn-outline-danger" onclick="deleteTask(${idx})">
                <i class="bi bi-trash"></i>
              </button>
            </div>
            <div class="mb-2">
              <span class="badge bg-${priorityClass}">${t.priority || 'Medium'} Priority</span>
              ${t.project ? `<span class="badge bg-light text-dark">${t.project}</span>` : ''}
            </div>
            ${t.required_role ? `<p class="text-muted small mb-2"><i class="bi bi-person-badge me-1"></i>${t.required_role}</p>` : ''}
            <div class="mb-3">
              ${reqBadges}
            </div>
            <div class="d-flex justify-content-between text-muted small">
              <span><i class="bi bi-hourglass me-1"></i>${t.effort}h effort</span>
              ${t.min_experience ? `<span><i class="bi bi-award me-1"></i>${t.min_experience}+ years</span>` : ''}
            </div>
          </div>
        </div>
      </div>
    `;
  }).join('');
  
  return `
    <div class="container">
      <div class="page-header">
        <div class="d-flex justify-content-between align-items-center">
          <div>
            <h2><i class="bi bi-list-task me-2"></i>Tasks</h2>
            <p class="mb-0">Browse and manage all defined tasks</p>
          </div>
          <button class="btn btn-success" onclick="navigateTo('add-task')">
            <i class="bi bi-plus-circle me-2"></i>Add Task
          </button>
        </div>
      </div>
      <div class="row g-4">
        ${taskCards}
      </div>
    </div>
  `;
}

function renderResultsPage() {
  const hasData = members.length > 0 && tasks.length > 0;
  const hasResults = projects.length > 0 || assignments.length > 0;
  
  let content = `
    <div class="container">
      <div class="page-header">
        <div class="d-flex justify-content-between align-items-center">
          <div>
            <h2><i class="bi bi-diagram-3-fill me-2"></i>Assignment Results</h2>
            <p class="mb-0">Intelligent role-based task assignments</p>
          </div>
          <div>
            ${hasData ? `<button class="btn btn-success me-2" onclick="runAssignment()" id="runBtn">
              <i class="bi bi-play-circle me-2"></i>Run Assignment
            </button>` : ''}
            ${hasResults ? `<button class="btn btn-outline-primary" onclick="exportJSON()">
              <i class="bi bi-download me-2"></i>Export JSON
            </button>` : ''}
          </div>
        </div>
      </div>
  `;
  
  if (!hasData) {
    content += `
      <div class="text-center py-5">
        <i class="bi bi-diagram-3" style="font-size: 4rem; color: #ddd;"></i>
        <h4 class="mt-3 text-muted">No data available</h4>
        <p class="text-muted">Add team members and tasks to run assignments</p>
        <div class="mt-4">
          <button class="btn btn-primary me-2" onclick="navigateTo('add-member')">
            <i class="bi bi-person-plus me-2"></i>Add Members
          </button>
          <button class="btn btn-success" onclick="navigateTo('add-task')">
            <i class="bi bi-plus-circle me-2"></i>Add Tasks
          </button>
        </div>
      </div>
    `;
  } else if (!hasResults) {
    content += `
      <div class="text-center py-5">
        <i class="bi bi-play-circle" style="font-size: 4rem; color: #667eea;"></i>
        <h4 class="mt-3">Ready to Run Assignment</h4>
        <p class="text-muted">${members.length} members and ${tasks.length} tasks available</p>
        <button class="btn btn-success btn-lg mt-3" onclick="runAssignment()">
          <i class="bi bi-play-circle me-2"></i>Run Assignment Algorithm
        </button>
      </div>
    `;
  } else {
    content += `<div id="resultsContainer">${renderProjectResults()}</div>`;
  }
  
  content += `</div>`;
  return content;
}

function renderProjectResults() {
  let html = '';
  
  if (projects.length > 0) {
    html += '<div class="row g-4 mb-4">';
    projects.forEach(project => {
      html += `<div class="col-lg-6">${renderProjectCard(project)}</div>`;
    });
    html += '</div>';
    
    // Unassigned items
    html += renderUnassignedItems();
  }
  
  return html;
}

function renderProjectCard(project) {
  let leadHTML = '';
  if (project.lead) {
    const lead = project.lead;
    const seniorityClass = getSeniorityBadgeClass(lead.seniority);
    leadHTML = `
      <div class="lead-section">
        <div class="d-flex align-items-start gap-3">
          <div class="lead-icon">
            <i class="bi bi-person-badge-fill" style="font-size: 2rem;"></i>
          </div>
          <div class="flex-grow-1">
            <div class="d-flex align-items-center gap-2 mb-2">
              <h6 class="mb-0 fw-bold">${lead.member}</h6>
              <span class="badge ${seniorityClass}">${lead.seniority}</span>
              <span class="badge bg-light text-dark">${lead.experience} years</span>
            </div>
            <p class="mb-2 small text-muted">${lead.task}</p>
            <div class="d-flex gap-2 align-items-center">
              <span class="badge bg-success">Match: ${lead.score.toFixed(2)}</span>
              <span class="text-muted small">${lead.role}</span>
            </div>
          </div>
        </div>
      </div>
    `;
  }
  
  let teamHTML = '';
  if (project.team && project.team.length > 0) {
    const teamRows = project.team.map(member => {
      const seniorityClass = getSeniorityBadgeClass(member.seniority);
      return `
        <tr>
          <td>
            <strong>${member.member}</strong>
            <span class="badge ${seniorityClass} badge-sm ms-2">${member.seniority}</span>
          </td>
          <td>${member.task}</td>
          <td><span class="badge bg-success">${member.score.toFixed(2)}</span></td>
        </tr>
      `;
    }).join('');
    
    teamHTML = `
      <div class="team-section">
        <h6 class="mb-3"><i class="bi bi-people-fill me-2"></i>Team Members</h6>
        <table class="table table-sm table-hover mb-0">
          <thead>
            <tr>
              <th>Member</th>
              <th>Task</th>
              <th>Score</th>
            </tr>
          </thead>
          <tbody>
            ${teamRows}
          </tbody>
        </table>
      </div>
    `;
  }
  
  return `
    <div class="project-card shadow-sm">
      <div class="project-header">
        <h5 class="mb-0">${project.project_name}</h5>
        <small class="text-muted">${(project.lead ? 1 : 0) + (project.team ? project.team.length : 0)} members assigned</small>
      </div>
      ${leadHTML}
      ${teamHTML}
    </div>
  `;
}

function renderUnassignedItems() {
  const assignedTaskNames = new Set();
  projects.forEach(project => {
    if (project.lead) assignedTaskNames.add(project.lead.task);
    if (project.team) {
      project.team.forEach(member => assignedTaskNames.add(member.task));
    }
  });
  
  const unassignedTasks = tasks.filter(task => !assignedTaskNames.has(task.name));
  
  const assignedMemberNames = new Set();
  projects.forEach(project => {
    if (project.lead) assignedMemberNames.add(project.lead.member);
    if (project.team) {
      project.team.forEach(member => assignedMemberNames.add(member.member));
    }
  });
  
  const unassignedMembers = members.filter(member => !assignedMemberNames.has(member.name));
  
  let html = '';
  
  if (unassignedTasks.length > 0) {
    const taskItems = unassignedTasks.map(task => {
      const reqBadges = Object.entries(task.required_skills)
        .map(([skill, level]) => `<span class="badge bg-secondary badge-sm me-1">${skill}: ${level}</span>`)
        .join('');
      
      return `
        <li class="list-group-item">
          <div class="d-flex justify-content-between align-items-start">
            <div>
              <strong>${task.name}</strong>
              ${task.project ? `<span class="badge bg-light text-dark ms-2">${task.project}</span>` : ''}
              <div class="mt-2">${reqBadges}</div>
              <small class="text-muted">
                Effort: ${task.effort}h | 
                ${task.required_role ? `Role: ${task.required_role} | ` : ''}
                ${task.min_experience ? `Min. Exp: ${task.min_experience} yrs | ` : ''}
                Priority: ${task.priority || 'Medium'}
              </small>
            </div>
          </div>
        </li>
      `;
    }).join('');
    
    html += `
      <div class="card shadow-sm border-warning" style="border-left-width: 4px !important; border-radius: 12px;">
        <div class="card-body">
          <h5 class="card-title text-warning">
            <i class="bi bi-exclamation-triangle-fill me-2"></i>Unassigned Tasks
          </h5>
          <p class="text-muted small">These tasks could not be assigned due to lack of qualified members or availability.</p>
          <ul class="list-group">
            ${taskItems}
          </ul>
        </div>
      </div>
    `;
  }
  
  if (unassignedMembers.length > 0) {
    const memberCards = unassignedMembers.map(member => {
      const skillBadges = Object.entries(member.skills)
        .map(([skill, level]) => `<span class="skill-badge">${skill}: ${level}</span>`)
        .join(' ');
      
      const seniorityClass = getSeniorityBadgeClass(member.seniority);
      
      return `
        <div class="col-md-6 col-lg-4">
          <div class="card member-card shadow-sm h-100">
            <div class="card-body">
              <div class="d-flex justify-content-between align-items-start mb-3">
                <h5 class="card-title mb-0">${member.name}</h5>
                <span class="badge bg-success">Available</span>
              </div>
              <div class="mb-2">
                <span class="badge ${seniorityClass}">${member.seniority || 'N/A'}</span>
                <span class="badge bg-light text-dark">${member.experience || 0} years</span>
              </div>
              <div class="mb-3">
                ${skillBadges}
              </div>
              <div class="d-flex justify-content-between text-muted small">
                <span><i class="bi bi-clock me-1"></i>${member.availability}h available</span>
                <span><i class="bi bi-activity me-1"></i>${(member.workload * 100).toFixed(0)}% workload</span>
              </div>
            </div>
          </div>
        </div>
      `;
    }).join('');
    
    html += `
      <div class="mt-4">
        <div class="d-flex align-items-center mb-3">
          <h5 class="mb-0 text-info">
            <i class="bi bi-people-fill me-2"></i>Available Members
          </h5>
          <span class="badge bg-info ms-2">${unassignedMembers.length}</span>
        </div>
        <p class="text-muted small mb-3">These members were not assigned to any tasks and are available for other work.</p>
        <div class="row g-4">
          ${memberCards}
        </div>
      </div>
    `;
  }
  
  return html;
}

function getSeniorityBadgeClass(seniority) {
  const classes = {
    "Lead": "bg-danger",
    "Senior": "bg-warning text-dark",
    "Mid": "bg-info text-dark",
    "Junior": "bg-secondary"
  };
  return classes[seniority] || "bg-secondary";
}

// ===== FORM HANDLERS =====

function initAddMemberForm() {
  addSkillRow();
  
  const workRange = document.getElementById("mWork");
  const workVal = document.getElementById("mWorkVal");
  workRange.addEventListener("input", () => {
    workVal.textContent = (parseFloat(workRange.value) * 100).toFixed(0) + '%';
  });
  
  document.getElementById("memberForm").addEventListener("submit", e => {
    e.preventDefault();
    
    const name = document.getElementById("mName").value.trim();
    const availability = parseInt(document.getElementById("mAvail").value);
    const workload = parseFloat(document.getElementById("mWork").value);
    const experience = parseInt(document.getElementById("mExperience").value) || 0;
    const seniority = document.getElementById("mSeniority").value;
    
    const skillRows = document.querySelectorAll(".skill-row");
    const skills = {};
    
    skillRows.forEach(row => {
      const skillName = row.querySelector(".skill-name").value.trim();
      const skillLevel = parseInt(row.querySelector(".skill-level").value);
      if (skillName) {
        skills[skillName] = skillLevel;
      }
    });
    
    if (Object.keys(skills).length === 0) {
      showToast("Please add at least one skill", "warning");
      return;
    }
    
    members.push({ name, skills, availability, workload, experience, seniority });
    saveToStorage();
    showToast(`Member "${name}" added successfully!`, "success");
    
    setTimeout(() => navigateTo('view-members'), 800);
  });
}

function initAddTaskForm() {
  addReqRow();
  
  document.getElementById("taskForm").addEventListener("submit", e => {
    e.preventDefault();
    
    const name = document.getElementById("tTitle").value.trim();
    const effort = parseInt(document.getElementById("tEffort").value);
    const priority = document.getElementById("tPriority").value;
    const required_role = document.getElementById("tRole").value.trim() || null;
    const min_experience = parseInt(document.getElementById("tMinExp").value) || 0;
    const project = document.getElementById("tProject").value.trim() || null;
    
    const reqRows = document.querySelectorAll(".req-row");
    const required_skills = {};
    
    reqRows.forEach(row => {
      const skillName = row.querySelector(".req-name").value.trim();
      const skillLevel = parseInt(row.querySelector(".req-level").value);
      if (skillName) {
        required_skills[skillName] = skillLevel;
      }
    });
    
    if (Object.keys(required_skills).length === 0) {
      showToast("Please add at least one required skill", "warning");
      return;
    }
    
    tasks.push({ name, required_skills, effort, priority, required_role, min_experience, project });
    saveToStorage();
    showToast(`Task "${name}" added successfully!`, "success");
    
    setTimeout(() => navigateTo('view-tasks'), 800);
  });
}

function addSkillRow() {
  const container = document.getElementById("skillRows");
  const div = document.createElement("div");
  div.className = "row g-2 align-items-center mb-2 skill-row";
  div.innerHTML = `
    <div class="col-5">
      <input class="form-control skill-name" placeholder="Skill name (e.g., Python)" required>
    </div>
    <div class="col-5">
      <div class="d-flex align-items-center gap-2">
        <input type="range" class="form-range skill-level" min="1" max="5" step="1" value="3">
        <span class="badge bg-info skill-val" style="min-width: 40px;">3</span>
      </div>
    </div>
    <div class="col-2">
      <button type="button" class="btn btn-outline-danger btn-sm w-100 remove-skill">
        <i class="bi bi-trash"></i>
      </button>
    </div>
  `;
  container.appendChild(div);
  
  const range = div.querySelector(".skill-level");
  const badge = div.querySelector(".skill-val");
  range.addEventListener("input", () => {
    badge.textContent = range.value;
  });
  
  div.querySelector(".remove-skill").addEventListener("click", () => div.remove());
}

function addReqRow() {
  const container = document.getElementById("reqRows");
  const div = document.createElement("div");
  div.className = "row g-2 align-items-center mb-2 req-row";
  div.innerHTML = `
    <div class="col-5">
      <input class="form-control req-name" placeholder="Required skill" required>
    </div>
    <div class="col-5">
      <div class="d-flex align-items-center gap-2">
        <input type="range" class="form-range req-level" min="1" max="5" step="1" value="3">
        <span class="badge bg-secondary req-val" style="min-width: 40px;">3</span>
      </div>
    </div>
    <div class="col-2">
      <button type="button" class="btn btn-outline-danger btn-sm w-100 remove-req">
        <i class="bi bi-trash"></i>
      </button>
    </div>
  `;
  container.appendChild(div);
  
  const range = div.querySelector(".req-level");
  const badge = div.querySelector(".req-val");
  range.addEventListener("input", () => {
    badge.textContent = range.value;
  });
  
  div.querySelector(".remove-req").addEventListener("click", () => div.remove());
}

function deleteMember(idx) {
  if (confirm(`Delete member "${members[idx].name}"?`)) {
    const name = members[idx].name;
    members.splice(idx, 1);
    saveToStorage();
    showToast(`Member "${name}" deleted`, "info");
    navigateTo('view-members');
  }
}

function deleteTask(idx) {
  if (confirm(`Delete task "${tasks[idx].name}"?`)) {
    const name = tasks[idx].name;
    tasks.splice(idx, 1);
    saveToStorage();
    showToast(`Task "${name}" deleted`, "info");
    navigateTo('view-tasks');
  }
}

// ===== ASSIGNMENT LOGIC =====

async function runAssignment() {
  if (!members.length || !tasks.length) {
    showToast("Please add at least one member and one task", "warning");
    return;
  }
  
  const btn = document.getElementById("runBtn");
  if (btn) {
    btn.disabled = true;
    btn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Processing...';
  }
  
  try {
    const payload = {
      team_members: members.map((m, idx) => ({
        id: idx + 1,
        name: m.name,
        skills: m.skills,
        availability: parseFloat(m.availability),
        workload: parseFloat(m.workload),
        experience: m.experience || 0,
        seniority: m.seniority || "Junior"
      })),
      tasks: tasks.map((t, idx) => ({
        id: idx + 1,
        title: t.name,
        requirements: t.required_skills,
        effort: parseFloat(t.effort),
        required_role: t.required_role || null,
        priority: t.priority || "Medium",
        min_experience: t.min_experience || 0,
        project: t.project || null
      }))
    };
    
    const response = await fetch("http://localhost:5000/api/assign", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    
    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.error || "Assignment failed");
    }
    
    const data = await response.json();
    assignments = data.assignments || [];
    projects = data.projects || [];
    
    showToast(`Assignment complete! ${data.total_assigned} of ${data.total_tasks} tasks assigned`, "success");
    
    // Refresh results page
    setTimeout(() => {
      navigateTo('results');
    }, 1000);
    
  } catch (e) {
    showToast("Error: " + e.message, "danger");
    console.error(e);
  } finally {
    if (btn) {
      btn.disabled = false;
      btn.innerHTML = '<i class="bi bi-play-circle me-2"></i>Run Assignment';
    }
  }
}

// ===== UTILITY FUNCTIONS =====

async function loadSampleData() {
  try {
    const response = await fetch('http://localhost:5000/api/sample-data');
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    const data = await response.json();
    
    members = data.employees.map(emp => ({
      name: emp.name,
      skills: emp.skills,
      availability: emp.availability,
      workload: emp.workload,
      experience: emp.experience,
      seniority: emp.seniority
    }));
    
    tasks = data.tasks.map(task => ({
      name: task.title,
      required_skills: task.requirements,
      effort: task.effort,
      required_role: task.required_role,
      priority: task.priority,
      min_experience: task.min_experience,
      project: task.project
    }));
    
    saveToStorage();
    showToast(`Successfully loaded ${members.length} employees and ${tasks.length} tasks!`, "success");
    
    setTimeout(() => navigateTo('home'), 1000);
    
  } catch (error) {
    console.error('Error loading sample data:', error);
    showToast('Error loading sample data. Make sure the backend server is running.', "danger");
  }
}

function exportJSON() {
  const exportData = {
    projects: projects,
    assignments: assignments,
    members: members,
    tasks: tasks
  };
  const blob = new Blob([JSON.stringify(exportData, null, 2)], {type:"application/json"});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "assignment-results.json";
  a.click();
  URL.revokeObjectURL(a.href);
  showToast("JSON exported successfully!", "success");
}

function showToast(message, type = "success") {
  const bgClass = type === "success" ? "bg-success" : 
                  type === "danger" ? "bg-danger" : 
                  type === "warning" ? "bg-warning" : 
                  "bg-info";
  
  const toast = document.createElement("div");
  toast.className = `alert alert-${type} alert-dismissible fade show position-fixed shadow-lg`;
  toast.style.cssText = "top: 80px; right: 20px; z-index: 9999; min-width: 300px; border-radius: 12px;";
  toast.innerHTML = `
    <div class="d-flex align-items-center">
      <i class="bi ${type === 'success' ? 'bi-check-circle-fill' : type === 'danger' ? 'bi-x-circle-fill' : 'bi-info-circle-fill'} me-2"></i>
      <span>${message}</span>
      <button type="button" class="btn-close ms-auto" data-bs-dismiss="alert"></button>
    </div>
  `;
  
  document.body.appendChild(toast);
  
  setTimeout(() => {
    toast.classList.remove('show');
    setTimeout(() => toast.remove(), 300);
  }, 3000);
}

// ===== INITIALIZATION =====

document.addEventListener('DOMContentLoaded', function() {
  loadFromStorage();
  navigateTo('home');
});

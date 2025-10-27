# Yukti Sutra - Intelligent Role-Based Task Assignment System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**An AI-powered system that intelligently assigns project roles based on member skills, experience, workload, and availability.**

</div>

---

## ✨ Features

### 🎯 Intelligent Assignment
- **Two-Pass Greedy Algorithm**: Assigns project leads first, then team members
- **Smart Scoring System**: 60% skill match + 30% experience + 10% availability - workload penalty
- **Role-Based Filtering**: Automatically filters candidates by seniority and required experience
- **Project Grouping**: Organizes assignments by project with clear lead/team hierarchy

### 👥 Member Management
- Add team members with skills (1-5 scale)
- Track experience (years) and seniority levels (Lead, Senior, Mid-Level, Junior)
- Monitor availability and current workload
- View all members in beautiful card layouts

### 📋 Task Management
- Create tasks with required skills and effort estimates
- Define required roles and minimum experience
- Set priority levels (High, Medium, Low)
- Organize tasks by project

### 🎨 Modern UI
- **Purple Gradient Theme**: Professional design with smooth animations
- **Card-Based Layouts**: Clean, organized information display
- **SPA Navigation**: Separate pages for each feature
- **Responsive Design**: Works perfectly on all screen sizes
- **LocalStorage**: Automatic data persistence across sessions

### 📊 Results & Analytics
- Project-grouped assignment results
- Lead and team member separation
- Unassigned tasks and available members clearly displayed
- Match scores for quality assessment
- JSON export functionality

---

## 🏗️ Project Structure

```
skill_assignment/
├── backend/
│   ├── app/
│   │   ├── algorithms/         # Two-pass greedy assignment algorithm
│   │   ├── api/                # Flask REST API endpoints
│   │   ├── models/             # Member, Task, Project data models
│   │   ├── schemas/            # Request/Response validation schemas
│   │   └── data_structures/    # Graph and tree implementations
│   ├── data/                   # Sample datasets (25 employees, 14 tasks)
│   ├── tests/                  # Comprehensive unit tests (11 tests)
│   ├── config.py               # Application configuration
│   ├── requirements.txt        # Python dependencies
│   └── run.py                  # Flask application entry point
├── frontend/
│   ├── index.html              # Modern SPA structure
│   ├── app.js                  # JavaScript functionality (1100+ lines)
│   ├── styles.css              # Purple gradient styling (400+ lines)
│   └── NEW_UI_QUICK_START.md   # Frontend documentation
├── data/
│   ├── sample_employees.json   # 25 realistic employee profiles
│   └── sample_tasks.json       # 14 tasks across 3 projects
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites
- **Python 3.11+** (not compatible with Python 3.13+)
- Modern web browser (Chrome, Edge, Firefox)

### Backend Setup

1. **Navigate to backend directory**:
   ```powershell
   cd skill_assignment/backend
   ```

2. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

3. **Run the Flask server**:
   ```powershell
   python run.py
   ```

   The server will start on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**:
   ```powershell
   cd skill_assignment/frontend
   ```

2. **Open in browser**:
   ```powershell
   start index.html
   ```

   Or simply double-click `index.html` in File Explorer

---

## 📖 Usage Guide

### Getting Started
1. **Load Demo Data**: Click "Load Demo Data" on the home page to fetch sample employees and tasks from the backend
2. **Add Members**: Navigate to "Add Member" to add team members with their skills and experience
3. **Add Tasks**: Go to "Add Task" to create tasks with requirements and priorities
4. **Run Assignment**: Visit "Results" page and click "Run Assignment" to execute the algorithm
5. **View Results**: See project-grouped assignments with leads and team members
6. **Export**: Download assignment results as JSON for further processing

### Key Concepts

#### Seniority Levels
- **Lead**: Experienced leaders (4+ years typically)
- **Senior**: Senior developers (3+ years)
- **Mid-Level**: Intermediate developers (1-3 years)
- **Junior**: Entry-level developers (0-1 years)

#### Assignment Algorithm
1. **First Pass**: Assigns project leads from Senior/Lead members meeting experience requirements
2. **Second Pass**: Assigns remaining tasks to best-matching team members
3. **Scoring**: Evaluates candidates based on skill match, experience, and availability
4. **Filtering**: Only considers candidates meeting minimum requirements

#### Data Persistence
- All members and tasks are automatically saved to browser localStorage
- Data persists across browser sessions
- Clear data: Open browser console and run `localStorage.clear()`

---

## 🔧 API Endpoints

### POST `/api/assign`
Execute task assignment algorithm

**Request Body**:
```json
{
  "team_members": [
    {
      "id": 1,
      "name": "John Doe",
      "skills": {"Python": 4, "Flask": 3},
      "availability": 40,
      "workload": 0.5,
      "experience": 5,
      "seniority": "Senior"
    }
  ],
  "tasks": [
    {
      "id": 1,
      "title": "API Development",
      "requirements": {"Python": 3, "Flask": 3},
      "effort": 20,
      "required_role": "Developer",
      "priority": "High",
      "min_experience": 2,
      "project": "Backend Refactor"
    }
  ]
}
```

**Response**:
```json
{
  "projects": [
    {
      "project_name": "Backend Refactor",
      "lead": {
        "member": "John Doe",
        "task": "API Development",
        "score": 0.95,
        "seniority": "Senior",
        "experience": 5,
        "role": "Developer"
      },
      "team": []
    }
  ],
  "assignments": [...],
  "total_tasks": 1,
  "total_assigned": 1
}
```

### GET `/api/sample-data`
Fetch sample employees and tasks

**Response**:
```json
{
  "employees": [...],
  "tasks": [...]
}
```

---

## 🧪 Testing

Run the comprehensive test suite:

```powershell
cd backend
pytest tests/ -v
```

**Test Coverage**:
- ✅ Member model validation
- ✅ Task model validation
- ✅ Project grouping logic
- ✅ Two-pass assignment algorithm
- ✅ Lead prioritization
- ✅ Skill matching
- ✅ Experience filtering
- ✅ Unassigned item tracking
- ✅ API endpoint responses

---

## 🎨 UI Customization

### Colors
Edit `frontend/styles.css` to customize the color scheme:

```css
/* Primary purple gradient */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

/* Seniority badges */
--lead-color: #764ba2;
--senior-color: #4299e1;
--mid-color: #48bb78;
--junior-color: #ed8936;
```

### Styling
- **Border Radius**: 16px (soft, modern)
- **Font**: Inter (Google Fonts)
- **Animations**: Smooth transitions with 0.3s duration
- **Cards**: White background with hover elevation

---

## 📊 Sample Data

### Employees (25 total)
- 4 Leads (8-12 years experience)
- 6 Senior (5-8 years experience)
- 10 Mid-Level (2-4 years experience)
- 5 Junior (0-2 years experience)

### Tasks (14 total)
- **Sales Analysis Model Development**: 6 tasks
- **Customer Dashboard**: 5 tasks
- **DevOps Infrastructure**: 3 tasks

### Skills Covered
Python, Machine Learning, TensorFlow, Data Analysis, JavaScript, React, Node.js, TypeScript, Docker, Kubernetes, AWS, CI/CD, and more

---

## 🛠️ Technology Stack

### Backend
- **Framework**: Flask 3.0
- **ML Library**: scikit-learn 1.3+
- **Deep Learning**: TensorFlow 2.13+
- **Language**: Python 3.11+

### Frontend
- **Framework**: Bootstrap 5.3
- **Icons**: Bootstrap Icons 1.11
- **Font**: Inter (Google Fonts)
- **Storage**: Browser LocalStorage API

### Algorithm
- **Type**: Two-pass greedy algorithm
- **Complexity**: O(n × m) where n = members, m = tasks
- **Optimization**: Lead prioritization, experience filtering

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes**
4. **Run tests**: `pytest tests/ -v`
5. **Commit your changes**: `git commit -m 'Add amazing feature'`
6. **Push to branch**: `git push origin feature/amazing-feature`
7. **Open a Pull Request**

### Development Guidelines
- Follow PEP 8 style guide for Python code
- Add unit tests for new features
- Update documentation as needed
- Keep the UI consistent with the purple gradient theme

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Inspired by modern AI-powered project management tools
- Built with love using Flask and Bootstrap
- Special thanks to the open-source community

---

## 📧 Contact

For questions, suggestions, or issues, please open an issue on GitHub.

---

<div align="center">

**Yukti Sutra** - Strategy for Intelligent Assignment

Made with ❤️ using Python and JavaScript

</div>
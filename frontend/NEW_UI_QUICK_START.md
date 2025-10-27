# 🚀 Yukti Sutra - Quick Start Guide

## How to Access the Interface

The modern Yukti Sutra interface is ready to use!

### Option 1: Direct File Access (Simple)
1. Open File Explorer and navigate to: `E:\intelligent-assignment-web\skill_assignment\frontend\`
2. Right-click on `index.html`
3. Choose "Open with" → Your web browser (Chrome, Edge, Firefox, etc.)

### Option 2: Through VS Code (Recommended)
1. In VS Code, open `frontend/index.html`
2. Right-click in the editor
3. Select "Open with Live Server" (if you have the Live Server extension)
   - OR use the preview feature

### Option 3: With Backend Server Running
1. Make sure the Flask backend is running:
   ```powershell
   cd E:\intelligent-assignment-web\skill_assignment\backend
   python run.py
   ```
2. Open `index.html` in your browser using Option 1 or 2
3. Click "Load Demo Data" to fetch sample employees and tasks from the backend

---

## ✨ New Features

### Modern Design
- **Purple Gradient Theme**: Professional color scheme (#667eea → #764ba2)
- **Card-Based Layouts**: Clean, organized information display
- **Smooth Animations**: Enhanced user experience with transitions
- **Responsive Design**: Works on all screen sizes

### Navigation
- **Separate Pages**: 
  - 🏠 Home - Overview with statistics and feature cards
  - 👤 Add Member - Clean form to add team members
  - 📋 Add Task - Intuitive task creation
  - 👥 View Members - Card grid display of all members
  - 📊 View Tasks - Card grid display of all tasks
  - 🎯 Results - Assignment results with project grouping

### Key Functionality
- ✅ **Add Members**: With skills (1-5 scale), availability, workload, experience, seniority
- ✅ **Add Tasks**: With required skills, effort, priority, role, min experience, project
- ✅ **View All Data**: Beautiful card displays with badges and status indicators
- ✅ **Run Assignment**: Two-pass greedy algorithm via Flask API
- ✅ **Project Grouping**: Results organized by project with leads highlighted
- ✅ **Unassigned Items**: Clearly shows tasks that couldn't be assigned and available members
- ✅ **LocalStorage**: Data persists across browser sessions
- ✅ **Load Demo Data**: One-click sample data loading from backend
- ✅ **Export Results**: Download assignment results as JSON

---

## 🎨 Design Highlights

### Color Scheme
- Primary Purple: `#667eea` to `#764ba2` gradient
- Seniority Badges:
  - Lead: Purple (`#764ba2`)
  - Senior: Blue (`#4299e1`)
  - Mid-Level: Green (`#48bb78`)
  - Junior: Orange (`#ed8936`)
- Priority Badges:
  - High: Red
  - Medium: Yellow
  - Low: Secondary

### Typography
- Font Family: Inter (modern, professional)
- Headings: Bold, clean
- Body: Readable 15px base size

### UI Elements
- Border Radius: 16px (soft, modern corners)
- Shadows: Subtle elevation for depth
- Hover Effects: Smooth scale transforms
- Cards: White background with hover elevation

---

## 🔄 Project Structure

The Yukti Sutra interface consists of:

| File | Purpose |
|------|---------|
| `index.html` | Main HTML structure (SPA container) |
| `styles.css` | Complete modern styling (400+ lines) |
| `app.js` | Full JavaScript logic (1100+ lines) |

---

## 🔧 Technical Details

### Files
- **index.html**: Main HTML structure (SPA container)
- **styles.css**: Complete modern styling (400+ lines)
- **app.js**: Full JavaScript logic (1100+ lines)

### Key Functions
- `navigateTo(page)`: SPA routing
- `renderHomePage()`: Home page with stats
- `renderAddMemberPage()`: Member form
- `renderAddTaskPage()`: Task form
- `renderViewMembersPage()`: Member cards
- `renderViewTasksPage()`: Task cards
- `renderResultsPage()`: Assignment results
- `runAssignment()`: Calls Flask API
- `loadSampleData()`: Fetches demo data
- `exportJSON()`: Downloads results

### API Integration
- Endpoint: `http://localhost:5000/api/assign`
- Method: POST
- Payload: `{ team_members: [...], tasks: [...] }`
- Response: `{ projects: [...], assignments: [...], total_assigned, total_tasks }`
## 📝 Usage Tips

1. **Start with Demo Data**: Click "Load Demo Data" on the home page to see the system in action
2. **Add Members First**: Navigate to "Add Member" to add your team
3. **Then Add Tasks**: Go to "Add Task" to create work items
4. **Run Assignment**: Visit "Results" page and click "Run Assignment"
5. **Export if Needed**: Use the export button to save results as JSON

---

## 💡 Pro Tips

- **Keyboard Shortcuts**: Use browser back/forward for navigation history
- **Data Persistence**: Your data is saved automatically to localStorage
- **Multiple Browsers**: Data is stored per browser, not shared
- **Clear Data**: Open browser console and run `localStorage.clear()` to reset
- **Responsive**: Try resizing the window to see mobile layout

---

## 🐛 Troubleshooting

**Q: "Run Assignment" doesn't work?**
- A: Make sure Flask backend is running on `localhost:5000`

**Q: "Load Demo Data" fails?**
- A: Backend must be running. Start with: `python backend/run.py`

**Q: Data disappeared?**
- A: Check if you cleared browser cache/localStorage

**Q: Cards look broken?**
- A: Ensure `styles.css` is in the same folder as `index.html`

---

## 📞 Support

If you encounter issues:
1. Check browser console (F12) for errors
2. Verify all three files are in `frontend/` folder
3. Ensure backend server is running if using API features
4. Try clearing localStorage: `localStorage.clear()` in console

---

**Enjoy your new modern assignment system! 🎉**

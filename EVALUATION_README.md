# 📊 Evaluation Module - Documentation

## Overview

The evaluation module provides comprehensive metrics and visualizations to assess the quality of task assignments made by the Yukti Sutra system.

---

## 🎯 Metrics Calculated

### 1. **Accuracy**
- Percentage of assignments where members are qualified for their assigned tasks
- Formula: `Qualified Assignments / Total Assignments`
- Range: 0.0 to 1.0 (higher is better)

### 2. **Precision**
- Quality of assignments (avoiding unqualified assignments)
- Formula: `True Positives / (True Positives + False Positives)`
- Range: 0.0 to 1.0 (higher is better)

### 3. **Recall**
- Coverage of suitable assignments (not missing opportunities)
- Formula: `True Positives / (True Positives + False Negatives)`
- Range: 0.0 to 1.0 (higher is better)

### 4. **F1-Score**
- Harmonic mean of precision and recall
- Formula: `2 × (Precision × Recall) / (Precision + Recall)`
- Range: 0.0 to 1.0 (higher is better)

### 5. **Average Match Score**
- Average assignment quality score from the algorithm
- Based on skill match (60%), experience (30%), and availability (10%)
- Range: 0.0 to 1.0 (higher is better)

### 6. **Assignment Rate**
- Percentage of tasks that were successfully assigned
- Formula: `Assigned Tasks / Total Tasks`
- Range: 0.0 to 1.0 (higher is better)

---

## 📈 Visualizations Generated

### 1. **Confusion Matrix**
- Shows true positives, false positives, false negatives, and true negatives
- Helps identify assignment patterns
- Color-coded heatmap for easy interpretation

### 2. **Metrics Heatmap**
- Overview of all performance metrics in one view
- Color gradient from red (poor) to green (excellent)
- Quick visual assessment of system performance

### 3. **Skill Match Heatmap**
- Detailed view of skill matching for each assignment
- Shows how member skills compare to task requirements
- Identifies over-qualified or under-qualified assignments

---

## 🚀 Usage

### Running the Evaluation Script

```powershell
# Navigate to project directory
cd E:\intelligent-assignment-web\skill_assignment

# Run evaluation
python evaluate_assignment.py
```

### What It Does

1. **Loads Sample Data**: Reads employees and tasks from `data/` directory
2. **Runs Assignment**: Executes the two-pass greedy algorithm
3. **Calculates Metrics**: Computes accuracy, precision, recall, F1-score
4. **Generates Visualizations**: Creates PNG images of all metrics
5. **Saves Results**: Outputs to timestamped directory

### Output Structure

```
evaluation_results_YYYYMMDD_HHMMSS/
├── confusion_matrix.png          # Confusion matrix visualization
├── metrics_heatmap.png           # Performance metrics overview
├── skill_match_heatmap.png       # Skill matching details
└── metrics.json                  # Raw metrics data
```

---

## 📊 Example Output

### Terminal Output

```
======================================================================
                    YUKTI SUTRA - ASSIGNMENT EVALUATION                    
======================================================================

📂 Loading sample data...
   ✓ Loaded 25 employees
   ✓ Loaded 14 tasks

🔄 Converting data to models...
   ✓ Created 25 Member objects
   ✓ Created 14 Task objects

⚙️  Running assignment algorithm...
   • Algorithm: Two-Pass Greedy
   • Scoring: 60% skills + 30% experience + 10% availability
   ✓ Assigned 14 tasks

📊 Evaluating assignment quality...
   ✓ Evaluation complete

============================================================
            ASSIGNMENT EVALUATION SUMMARY
============================================================

📊 Performance Metrics:
  • Accuracy:   95.00%
  • Precision:  0.9500
  • Recall:     0.9500
  • F1-Score:   0.9500
  • Avg Match:  0.8750
  • Coverage:   100.00%

📈 Assignment Statistics:
  • Total Assignments: 14
  • Qualified:   13
  • Unqualified: 1
  • Missed:      0

============================================================

🎨 Generating visualizations...
   ✓ Confusion matrix saved: evaluation_results_20251030_143022/confusion_matrix.png
   ✓ Metrics heatmap saved: evaluation_results_20251030_143022/metrics_heatmap.png
   ✓ Skill match heatmap saved: evaluation_results_20251030_143022/skill_match_heatmap.png
   ✓ Metrics JSON saved: evaluation_results_20251030_143022/metrics.json

📁 All results saved to: evaluation_results_20251030_143022/

======================================================================
                      EVALUATION COMPLETE!
======================================================================

📊 Key Metrics:
   • Accuracy:  95.00%
   • Precision: 0.9500
   • Recall:    0.9500
   • F1-Score:  0.9500

📂 Output Directory: evaluation_results_20251030_143022/
📸 Generated 4 files

======================================================================
```

---

## 🧪 Running Tests

Test the evaluation module:

```powershell
cd backend
pytest tests/test_evaluation.py -v
```

### Test Coverage

- ✅ Perfect assignments (100% accuracy)
- ✅ Unqualified assignments detection
- ✅ Missed opportunities detection
- ✅ Confusion matrix generation
- ✅ Metrics heatmap generation
- ✅ Skill match heatmap generation
- ✅ Comprehensive report generation
- ✅ Ground truth comparison

---

## 📖 Interpreting Results

### High Accuracy (> 90%)
- System is assigning tasks to qualified members
- Skill requirements are well-matched
- Experience requirements are being met

### Low Precision (< 70%)
- Too many unqualified assignments
- Consider stricter filtering criteria
- May need more qualified team members

### Low Recall (< 70%)
- Missing assignment opportunities
- May have available qualified members not being utilized
- Consider adjusting workload thresholds

### Low F1-Score (< 70%)
- Overall system performance needs improvement
- Balance between precision and recall is off
- Review algorithm scoring parameters

---

## 🔧 Customization

### Modify Scoring Weights

Edit `backend/app/algorithms/assignment.py`:

```python
# Current weights
skill_match_weight = 0.6
experience_weight = 0.3
availability_weight = 0.1

# Adjust as needed
```

### Change Visualization Style

Edit colors in `backend/app/algorithms/evaluation.py`:

```python
# Confusion matrix
cmap='Blues'  # Try: 'Greens', 'Reds', 'viridis'

# Metrics heatmap
cmap='RdYlGn'  # Try: 'coolwarm', 'plasma'
```

---

## 📋 Requirements

All required packages are in `backend/requirements.txt`:

```
scikit-learn>=1.3.0  # For metrics calculations
matplotlib>=3.7.0    # For plotting
seaborn>=0.12.0      # For heatmaps
pandas>=2.0.0        # For data manipulation
```

Install them:

```powershell
cd backend
pip install -r requirements.txt
```

---

## 💡 Use Cases

### 1. **Algorithm Tuning**
- Run evaluation after changing algorithm parameters
- Compare metrics before/after changes
- Optimize for specific objectives (precision vs recall)

### 2. **Performance Monitoring**
- Regular evaluation on production assignments
- Track metrics over time
- Identify degradation in assignment quality

### 3. **Team Assessment**
- Identify skill gaps in the team
- See which tasks are hard to assign
- Plan training or hiring needs

### 4. **Reporting**
- Generate visual reports for stakeholders
- Document system performance
- Support decision-making

---

## 🐛 Troubleshooting

### Issue: "No module named 'matplotlib'"

```powershell
pip install matplotlib seaborn
```

### Issue: "FileNotFoundError: sample_employees.json"

Make sure you're running from the `skill_assignment/` directory:

```powershell
cd E:\intelligent-assignment-web\skill_assignment
python evaluate_assignment.py
```

### Issue: Images not generating

Check that you have write permissions in the current directory.

---

## 📞 API Integration (Optional)

While the evaluation runs in terminal, you can also use it programmatically:

```python
from app.algorithms.evaluation import AssignmentEvaluator

evaluator = AssignmentEvaluator()

# Evaluate
results = evaluator.evaluate_assignments(
    assignments,
    members=members,
    tasks=tasks
)

# Print summary
evaluator.print_summary()

# Generate visualizations
evaluator.generate_comprehensive_report(
    assignments, 
    members, 
    tasks,
    output_dir='my_evaluation'
)
```

---

## 📚 Additional Resources

- **Scikit-learn Metrics**: https://scikit-learn.org/stable/modules/model_evaluation.html
- **Confusion Matrix**: https://en.wikipedia.org/wiki/Confusion_matrix
- **Precision and Recall**: https://en.wikipedia.org/wiki/Precision_and_recall
- **F1 Score**: https://en.wikipedia.org/wiki/F-score

---

**Happy Evaluating! 📊✨**

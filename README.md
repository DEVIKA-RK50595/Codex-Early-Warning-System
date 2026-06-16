# CodeX: Student Behavioral Analytics Platform

## Basic Details

**Hosted Project Link:** **Hosted Project Link:** [https://codex-early-warning.streamlit.app/](https://codex-early-warning.streamlit.app/)
### Project Description:
CodeX is an ML-driven predictive engine and interactive web dashboard that detects student programming frustration in real-time using behavioral telemetry markers. Think of it as an automated early warning system for computer science educators to spot struggling students instantly before they fall behind.

### Problem Statement:
In traditional and remote computer science instruction, identifying a student who is completely stuck or experiencing critical blockers is highly inefficient. Instructors typically only notice failure *after* assignments are submitted, missing the crucial window for live, actionable intervention.

### Solution:
CodeX captures micro-behavioral streams during a live coding session—such as syntax errors, compilation frequencies, and test-driven progress—and runs optimized machine learning mathematical models to flag high-risk frustration profiles, immediately generating targeted debugging suggestions for the user or educator.

---

## Technical Details

**Languages:** Python  
**Frameworks:** Streamlit  
**Libraries:** NumPy, Pandas, Scikit-Learn (Training phase), Joblib (Evaluation phase)  
**Tools:** VS Code, Git, GitHub, Kaggle  

---

## Features

* **Real-Time Predictive Engine:** Computes risk metrics instantly utilizing a custom-engineered Logistic Regression formula running optimized Sigmoid activation calculations.
* **Zero-Overhead Performance Matrix:** Bypassed traditional serialized `.pkl` file dependencies by embedding learned algorithmic feature weights natively into Python, ensuring **100% cloud app uptime** and elimination of library version conflicts.
* **Dual-Column Variable Sliders:** Clean interactive controls matching micro-behavioral data points (e.g., error counts, git workflows, session timelines).
* **Automated Actionable Alerts:** Dynamically fires high-visibility visual notifications (Success/Alert statuses) paired with logical diagnostic troubleshooting recommendations based on classification outcomes.

---

## Implementation

### Installation

Ensure you have Python installed on your local computer, navigate to your project directory via terminal, and run the following setup commands:

```bash
# Navigate to the workspace folder
cd C:\Users\devik\Desktop\Codex_app

# Install project dependencies
pip install streamlit numpy

##Application Workflow:
1.Telemetry Capture: User specifies session behaviors (e.g., Language, Code lines, Errors, Commits) via dashboard controls.

2.Coefficient Matrix Computation: Python inputs metrics into optimized feature weights derived from training models over 1,500 data points.

3.Threshold Valuation: If probability sweeps past the 55% frustration boundary limit, the UI shifts immediately into warning configurations.
##screenshots
<img width="1852" height="906" alt="Screenshot 2026-06-16 201742" src="https://github.com/user-attachments/assets/a97688a8-0ed5-4b4c-92ee-f7c28b50510c" />
<img width="1001" height="567" alt="Screenshot 2026-06-16 201808" src="https://github.com/user-attachments/assets/eae81041-6286-4f53-a0e7-979989c2bd1e" />

##License
This project is licensed under the MIT License - see the LICENSE file for details.

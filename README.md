# Student Data Analysis (Python)

A beginner-friendly but practical data analysis and machine learning project using Python.  
This project analyzes student performance data, explores key factors affecting final grades, and builds a simple predictive model.

---

## Project Overview

The goal of this project is to:

- perform exploratory data analysis (EDA) on student data,
- identify relationships between study behavior and academic outcomes,
- build a baseline machine learning model to predict `final_grade`,
- present results in a clear, portfolio-ready format.

This project is designed to demonstrate core data skills for entry-level data analysis roles.

---

## Dataset

The dataset is stored in:

- `data/students.csv`

### Columns

- `student_id`: unique identifier
- `age`: student age
- `gender`: student gender (`M` / `F`)
- `study_hours_per_week`: weekly study time
- `attendance_percent`: class attendance percentage
- `previous_grade`: prior academic grade
- `final_grade`: final grade (target for regression)
- `passed`: pass status (`0` = fail, `1` = pass)

---

## Tech Stack

- **Language:** Python 3
- **Libraries:** pandas, numpy, matplotlib, seaborn, scikit-learn, jupyter
- **Tools:** VS Code, Git, GitHub
- **OS:** Fedora Linux

---

## Project Structure
```bash
student-data-analysis/
│
├── data/
│   └── students.csv
├── notebooks/
│   └── 01_eda_and_model.ipynb
├── src/
│   └── train.py
├── README.md
├── requirements.txt
└── .gitignore

---

## Setup & Installation

1. Clone the repository:

bash
git clone https://github.com/<your-username>/student-data-analysis.git
cd student-data-analysis

2. Create virtual environment:

bash
python -m venv venv

3. Activate virtual environment (Fedora/Linux):

bash
source venv/bin/activate

4. Install dependencies:

bash
pip install -r requirements.txt

---

## How to Run

### Option 1: Run analysis notebook

bash
jupyter notebook

Open:

- `notebooks/01_eda_and_model.ipynb`

### Option 2: Run training script

bash
python src/train.py

---

## Analysis Workflow

1. Data loading and validation
2. Missing value check
3. Descriptive statistics
4. Visual exploration (distribution, correlation, scatter plots)
5. Feature selection
6. Train/test split
7. Model training (baseline regressor)
8. Evaluation (MAE, RMSE, R²)
9. Final insights and recommendations

---

## Example Results

> Replace these values with your actual outputs after running the model.

- **MAE:** ~2.8  
- **RMSE:** ~3.6  
- **R² Score:** ~0.89  

### Key Insights

- Students with higher attendance and study hours generally achieve better final grades.
- Previous grade is a strong predictor of final performance.
- Extremely low attendance is often associated with failing outcomes.

---

## Skills Demonstrated

- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Data visualization
- Supervised learning (regression)
- Model evaluation
- Project structuring for GitHub portfolio

---

## Future Improvements

- Add classification model to predict `passed` directly
- Perform hyperparameter tuning (GridSearchCV)
- Add feature importance plots
- Build interactive dashboard (Streamlit or Power BI)
- Use a larger and more realistic dataset

---

## Author

**Muhammad Zare**  
GitHub: [https://github.com/<your-username>](https://github.com/<your-username>)  
LinkedIn: [https://linkedin.com/in/<your-linkedin>](https://linkedin.com/in/<your-linkedin>)

---

## License

This project is open-source and available under the MIT License.


---

If you want, I can also give you:
1) a **Persian version** of this README, or  
2) a **“stronger for hiring managers” version** with more professional wording and quantified impact.
# 🔍 Data Exploration

This folder contains data loading and exploration utilities.

## Files

- **read-data.py**
  - Python script for data loading
  - Command-line data processing utilities
  - Helper functions for data inspection

## Usage

```bash
source ../.venv/bin/activate
python3 read-data.py
```

## Data Sources

The project uses the IBM HR Analytics Employee Attrition dataset:
- **Source**: Kaggle
- **Size**: 1,470 employees × 35 features
- **Target**: Attrition (Yes/No)
- **Quality**: 0 missing values, 0 duplicates

## Data Features

### Demographics
- Age, Gender, MaritalStatus, DistanceFromHome

### Employment
- JobTitle, Department, YearsAtCompany, YearsInCurrentRole

### Compensation
- MonthlyIncome, HourlyRate, StockOptionLevel, PercentSalaryHike

### Work Environment
- JobSatisfaction, EnvironmentSatisfaction, WorkLifeBalance, OverTime

### Performance
- PerformanceRating, YearsInCurrentRole, TrainingTimesLastYear

## See Also

- Main analysis: `../notebooks/processing-model.ipynb`
- Dataset exploration: `../notebooks/kaggle_dataset.ipynb`
- Data verification: `../notebooks/read_ibm_data.ipynb`

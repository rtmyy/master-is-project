# Processing Model - Employee Turnover Prediction

## 📊 Project Overview

This notebook presents a comprehensive post-defense analysis of an employee turnover prediction system using the IBM HR Analytics dataset. The analysis covers data quality assessment, feature preparation, model development, evaluation, and business applications.

## 🎯 Structure and Contents

### 1. **Purpose and Scope** (วัตถุประสงค์และขอบเขตของงาน)
   - Outlines the post-topic defense process direction
   - Defines analysis objectives for turnover prediction system

### 2. **Dataset Source and Provenance** (แหล่งที่มาและคุณลักษณะของชุดข้อมูล)
   - IBM HR Analytics Employee Attrition dataset (benchmark/fictional data)
   - Dataset limitations and provenance considerations

### 3. **Data Quality and Ethical Review** (การประเมินคุณภาพข้อมูลและจริยธรรม)
   - Missing value analysis
   - Duplicate row detection
   - Logical consistency audit
   - Fairness and demographic review

### 4. **Target and Feature Preparation** (การจัดเตรียมตัวแปรเป้าหมายและคุณลักษณะ)
   - Target variable (Attrition) conversion: Yes/No → Binary (1/0)
   - Feature selection and exclusion rationale
   - Feature engineering and preparation

### 5. **Train–Test Split** (การแบ่งข้อมูลแบบ Stratified)
   - Stratified 80:20 split with data leakage prevention
   - Holdout Test set for final evaluation
   - Class distribution verification

### 6. **Leak-Free Preprocessing Pipeline** (ท่อส่งข้อมูล Preprocessing)
   - Categorical encoding (One-Hot Encoder)
   - Feature scaling (StandardScaler)
   - Class imbalance handling within CV pipeline
   - Preprocessing isolation in cross-validation

### 7. **Model Strategies and Evaluation Metrics** (กลยุทธ์การจำลองและตัวชี้วัด)
   - **Models**: Baseline RF, Partial Undersampling RF (3:1), Full Undersampling RF (1:1)
   - **Metrics**: Average Precision (AP), Precision, Recall, F1-Score
   - **Rationale**: AP chosen for imbalanced classification, with supporting metrics

### 8. **Cross-Validation and Model Comparison** (ความสม่ำเสมอและการเปรียบเทียบ)
   - 5-Fold Stratified Cross-Validation
   - Repeated Stratified Cross-Validation for robustness
   - Model comparison on Training data
   - Best model selection based on AP

### 9. **Cost-Sensitive Threshold Analysis** (การวิเคราะห์เพื่อหาจุดตัดสินใจ)
   - Hypothetical cost ratios: 1:1, 2:1, 5:1, 10:1 (FN:FP)
   - Threshold selection from out-of-fold predictions
   - Expected Cost calculation: EC = Cost_FN × FN_rate + Cost_FP × FP_rate
   - Business context alignment

### 10. **Final Holdout Evaluation** (การประเมินผลบนชุดทดสอบ Holdout)
   - Evaluate best model and selected threshold on Holdout Test set
   - One-time evaluation to prevent data leakage
   - Comprehensive performance metrics

### 11. **Explainability with SHAP** (การวิเคราะห์ปัจจัยสำคัญเชิงลึก)
   - Global explanation: overall feature importance
   - Local explanation: individual prediction reasons
   - Business interpretation of key factors

### 12. **Retention Recommendations and DSS Prototype** (ระบบสนับสนุนการตัดสินใจ)
   - Decision Support System (DSS) framework
   - Turnover risk scoring
   - Targeted retention strategies
   - Proof-of-concept: web interface for HR decision-making

### 13. **System Evaluation and Limitations** (ข้อจำกัดและขอบเขต)
   - System performance assessment
   - Fairness and bias considerations
   - Future research directions
   - Model limitations and assumptions

### 14. **Implementation Timeline** (กรอบกำหนดเวลา)
   - Project roadmap and milestones
   - Resource allocation
   - Estimated timeframes (note: preliminary estimates)

### 15. **References** (แหล่งอ้างอิง)
   - Academic and practical sources
   - Tools and libraries used

---

## 🚀 Running the Notebook

### Prerequisites
- Python 3.9+
- Virtual environment (`.venv` directory)

### Installation

#### Option 1: Run with shell script (recommended)
```bash
./run_notebook.sh
```

#### Option 2: Run with Python directly
```bash
source .venv/bin/activate
python3 run_notebook.py
```

#### Option 3: Run as Jupyter notebook
```bash
jupyter notebook processing-model.ipynb
```

### Dependencies
The following packages will be automatically installed:
- `pandas` - Data manipulation
- `numpy` - Numerical computing
- `scikit-learn` - Machine learning
- `matplotlib` - Visualization
- `seaborn` - Statistical visualization
- `imbalanced-learn` - Handling class imbalance
- `kagglehub` - Dataset loading
- `shap` - Model explainability
- `jupyter` - Interactive notebooks
- `ipython` - IPython utilities

---

## 📈 Key Results

The analysis demonstrates:
- **Model Performance**: Baseline Random Forest achieves AP=0.52 (± 0.06) on training data
- **Class Imbalance Handling**: Undersampling strategies improve recall at trade-off cost
- **Threshold Optimization**: Cost-sensitive analysis identifies optimal decision boundaries
- **Business Application**: DSS framework enables informed HR decisions

---

## 📁 Project Structure

```
master-is-project/
├── processing-model.ipynb          # Main analysis notebook
├── run_notebook.py                 # Python script runner
├── run_notebook.sh                 # Shell script runner
├── run.sh                          # Legacy shell script
├── api/                            # API and ML model files
├── model/                          # Model training notebooks
├── open-data/                      # Data processing scripts
├── web/                            # Web interface (DSS prototype)
├── design/                         # Design artifacts
├── rf-model/                       # Serialized models
└── .venv/                          # Python virtual environment
```

---

## 🔍 Data Notes

- **Dataset**: IBM HR Analytics Employee Attrition (Kaggle)
- **Type**: Benchmark/Fictional dataset for demonstration
- **Size**: 1,470 employees × 35 features
- **Target**: Binary attrition classification (Yes/No → 1/0)
- **Imbalance**: ~16-17% positive class (attrition)

---

## ⚠️ Important Considerations

1. **Ethical Review**: This is a **fictional benchmark dataset**. Real HR applications require:
   - Fairness audits across protected attributes
   - Transparency with employees and stakeholders
   - Compliance with labor laws and regulations
   - Regular bias monitoring and mitigation

2. **Data Leakage**: The pipeline enforces leak-free preprocessing:
   - Scaling parameters fit only on training data
   - Undersampling applied within CV folds
   - Holdout test set used only for final evaluation

3. **Model Limitations**:
   - Assumes historical data reflects current conditions
   - Cannot capture unprecedented circumstances
   - Requires regular retraining as conditions change
   - Should complement, not replace, human HR judgment

---

## 📞 Support and Questions

For questions or issues:
1. Check the notebook documentation
2. Review the code comments and markdown sections
3. Consult the References section for external resources
4. Contact the project team

---

## 📄 License

This project is part of an Information Systems master's degree program.

---

**Last Updated**: November 22, 2026  
**Status**: Post-Defense Analysis  
**Version**: 1.0

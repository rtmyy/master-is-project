# Technical Architecture - Employee Turnover Prediction System

## 🏗️ System Architecture Overview

```
┌──────────────────────────────────────────────────────────────┐
│                   INPUT LAYER                                │
│  IBM HR Analytics Dataset (1,470 employees × 35 features)   │
└────────────────────┬─────────────────────────────────────────┘
                     │
┌────────────────────▼─────────────────────────────────────────┐
│                 DATA QUALITY LAYER                           │
│  • Missing Value Check (0 missing)                           │
│  • Duplicate Detection (0 duplicates)                        │
│  • Logical Consistency Audit                                │
│  • Fairness & Demographics Review                           │
└────────────────────┬─────────────────────────────────────────┘
                     │
┌────────────────────▼─────────────────────────────────────────┐
│              PREPROCESSING LAYER                             │
│  Leak-Free Pipeline:                                         │
│  ├─ Categorical Encoding (One-Hot Encoder)                 │
│  ├─ Numerical Scaling (StandardScaler)                      │
│  └─ Class Imbalance Handling (Undersampling)                │
└────────────────────┬─────────────────────────────────────────┘
                     │
┌────────────────────▼─────────────────────────────────────────┐
│            TRAIN-TEST SPLIT LAYER                            │
│  Stratified 80:20 Split:                                     │
│  ├─ Training Set: 1,176 samples (80%)                       │
│  ├─ Holdout Test: 294 samples (20%)                         │
│  └─ Class distribution maintained (≈16% attrition)          │
└────────────────────┬─────────────────────────────────────────┘
                     │
┌────────────────────▼─────────────────────────────────────────┐
│          MODEL TRAINING & EVALUATION LAYER                   │
│  5-Fold Stratified Cross-Validation:                        │
│  ├─ Baseline Random Forest (default params)                 │
│  ├─ Partial Undersampling RF (3:1 ratio)                    │
│  └─ Full Undersampling RF (1:1 ratio)                       │
└────────────────────┬─────────────────────────────────────────┘
                     │
┌────────────────────▼─────────────────────────────────────────┐
│      COST-SENSITIVE THRESHOLD OPTIMIZATION                   │
│  Out-of-Fold Predictions:                                    │
│  ├─ Cost Ratio 1:1 (balanced)                               │
│  ├─ Cost Ratio 2:1 (moderate priority)                      │
│  ├─ Cost Ratio 5:1 (high priority)                          │
│  └─ Cost Ratio 10:1 (critical priority)                     │
└────────────────────┬─────────────────────────────────────────┘
                     │
┌────────────────────▼─────────────────────────────────────────┐
│          HOLDOUT EVALUATION LAYER                            │
│  Final Performance Assessment:                               │
│  ├─ Average Precision (AP)                                  │
│  ├─ Precision, Recall, F1-Score                             │
│  └─ Confusion Matrix & ROC-AUC                              │
└────────────────────┬─────────────────────────────────────────┘
                     │
┌────────────────────▼─────────────────────────────────────────┐
│        EXPLAINABILITY LAYER (SHAP)                           │
│  ├─ Global Feature Importance                               │
│  ├─ Local Prediction Explanation                            │
│  └─ Contribution Plots                                      │
└────────────────────┬─────────────────────────────────────────┘
                     │
┌────────────────────▼─────────────────────────────────────────┐
│          DECISION SUPPORT SYSTEM (DSS)                       │
│  ├─ Risk Scoring Engine                                     │
│  ├─ HR Recommendation Module                                │
│  ├─ Web Interface (HTML)                                    │
│  └─ REST API (FastAPI)                                      │
└──────────────────────────────────────────────────────────────┘
```

---

## 🔄 Data Flow

### Phase 1: Data Preparation
```
Raw Data (1,470 × 35)
    ↓ [Filter out 4 non-predictive features]
Cleaned Data (1,470 × 30)
    ↓ [Stratified 80:20 split]
Training Set (1,176 × 30)  |  Holdout Test (294 × 30)
```

### Phase 2: Model Development
```
Training Set
    ↓ [5-Fold Stratified CV]
    ├─ Fold 1-5 Train (938 each)
    └─ Fold 1-5 Val (238 each)
    ↓ [Three strategies in parallel]
    ├─ Strategy 1: Baseline RF
    ├─ Strategy 2: Partial Undersampling (3:1)
    └─ Strategy 3: Full Undersampling (1:1)
    ↓ [Compare AP scores]
Best Model Selected (Best AP from CV)
```

### Phase 3: Threshold Optimization
```
Out-of-Fold Predictions (1,176 samples)
    ↓ [For each cost ratio]
    ├─ Cost 1:1 → Optimal threshold₁
    ├─ Cost 2:1 → Optimal threshold₂
    ├─ Cost 5:1 → Optimal threshold₃
    └─ Cost 10:1 → Optimal threshold₄
    ↓ [Calculate expected cost]
Expected Cost = (1 - FN_rate) × Cost_FN + FP_rate × Cost_FP
```

### Phase 4: Final Evaluation
```
Best Model + Best Threshold
    ↓ [Apply to Holdout Test Set - ONE TIME ONLY]
Test Predictions (294 samples)
    ↓ [Calculate metrics]
Final Performance Report
```

---

## 🎯 Key Algorithms & Methods

### 1. Preprocessing Pipeline
```python
# Leak-free preprocessing within CV
pipe = Pipeline([
    ('preprocessor', ColumnTransformer([
        ('num', StandardScaler(), numeric_cols),
        ('cat', OneHotEncoder(), categorical_cols)
    ])),
    ('classifier', RandomForestClassifier())
])

# Undersampling strategies
undersample_3to1 = RandomUnderSampler(sampling_strategy=0.33)
undersample_1to1 = RandomUnderSampler(sampling_strategy=1.0)
```

### 2. Cross-Validation Strategy
```python
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
# Prevents class imbalance issues in fold assignment
```

### 3. Cost-Sensitive Threshold
```python
def optimal_threshold(y_true, y_pred_proba, cost_fn, cost_fp):
    """Find threshold minimizing expected cost"""
    thresholds = np.linspace(0, 1, 100)
    costs = []
    
    for t in thresholds:
        y_pred = (y_pred_proba >= t).astype(int)
        tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()
        
        # Expected cost calculation
        fn_rate = fn / (fn + tp)  if (fn + tp) > 0 else 0
        fp_rate = fp / (fp + tn)  if (fp + tn) > 0 else 0
        cost = fn_rate * cost_fn + fp_rate * cost_fp
        
        costs.append(cost)
    
    return thresholds[np.argmin(costs)]
```

### 4. Evaluation Metrics

**Average Precision (AP)**
- Measures ability to rank positive class correctly
- Key for imbalanced classification
- Formula: Area under Precision-Recall curve

**Precision** = TP / (TP + FP)
- Of predicted attritions, how many are correct?

**Recall** = TP / (TP + FN)
- Of actual attritions, how many did we catch?

**F1-Score** = 2 × (Precision × Recall) / (Precision + Recall)
- Harmonic mean of Precision and Recall

---

## 📊 Class Imbalance Handling

### Problem
- Attrition rate: ~16% (1 in 6 employees)
- Naive classifier: always predict "No" → 84% accuracy
- Needs special handling

### Solutions Implemented
```
Strategy 1: Baseline RF
├─ No resampling
├─ Class weights: balanced
└─ Result: High precision, low recall

Strategy 2: Partial Undersampling (3:1)
├─ Majority : Minority = 3:1
├─ Moderate recall improvement
└─ Reasonable false positive rate

Strategy 3: Full Undersampling (1:1)
├─ Equal class balance
├─ Maximum recall
└─ Highest false positive rate
```

---

## 🛡️ Data Leakage Prevention

### Leak-Free Checklist ✓
- [x] Scaling fit on training fold only
- [x] Categorical encoding fit on training fold only
- [x] Undersampling performed within CV loop
- [x] Holdout test never seen during preprocessing
- [x] Holdout test evaluated only once (at end)
- [x] No information from test set used for hyperparameter tuning

### Potential Leakage (Avoided)
❌ Scaling entire dataset before split
❌ Feature selection based on holdout performance
❌ Reusing holdout set for model selection
❌ Hyperparameter tuning on holdout data

---

## 🔍 Feature Categories

### Demographic Features
- Age, Gender, MaritalStatus

### Employment Features
- JobTitle, Department, YearsAtCompany

### Compensation Features
- MonthlyIncome, HourlyRate, StockOptionLevel

### Work-Life Features
- OverTime, DistanceFromHome, RelocationInfo

### Satisfaction Features
- JobSatisfaction, EnvironmentSatisfaction, WorkLifeBalance

### Performance Features
- PerformanceRating, YearsInCurrentRole

---

## 🎓 Cost-Benefit Analysis Framework

### Cost Ratio Definition
- **Cost_FN** = Cost of missing an employee who actually attrites
- **Cost_FP** = Cost of retention intervention for non-attrition employee

### Business Scenarios
```
Ratio 1:1 (Balanced)
├─ Cost_FN = $1, Cost_FP = $1
├─ Suitable for general risk mitigation
└─ Threshold ≈ 0.5

Ratio 2:1 (Moderate)
├─ Cost_FN = $2, Cost_FP = $1
├─ Miss is twice as expensive as false alarm
└─ Threshold < 0.5 (more sensitive)

Ratio 5:1 (High Priority)
├─ Cost_FN = $5, Cost_FP = $1
├─ Losing critical employees is very costly
└─ Threshold ≈ 0.3

Ratio 10:1 (Crisis)
├─ Cost_FN = $10, Cost_FP = $1
├─ Extreme focus on retention
└─ Threshold ≈ 0.15
```

---

## 🚀 Model Selection Criteria

**Primary**: Average Precision (AP) on CV
- Measures ranking ability on imbalanced data
- Resistant to threshold changes
- More informative than accuracy

**Secondary**: Precision-Recall trade-off
- Precision: Avoid false alarms
- Recall: Don't miss key departures

**Tertiary**: Business alignment
- Expected cost on actual scenarios
- Actionability of recommendations

---

## 🔐 System Validation

### Input Validation
- Dataset size: 1,470 ± 20 samples
- Feature count: ~30 numeric/categorical
- Target: Binary (0/1) balanced check
- Missing values: 0 allowed

### Process Validation
- Train-test split: stratified (class distribution check)
- CV folds: 5, stratified
- Preprocessing: fitted on training data only
- Model training: standardized hyperparameters

### Output Validation
- Metrics in valid ranges [0, 1]
- Confusion matrix sums correctly
- Predictions bounded [0, 1] for probabilities
- Feature importance sums > 0

---

## 📈 Performance Expectations

Based on domain literature, expect:
- **AP Range**: 0.4–0.6 (class imbalance makes AP naturally lower)
- **Recall Range**: 0.15–0.70 (trade-off with precision)
- **Precision Range**: 0.3–0.8 (depends on strategy)

---

## 🔗 Integration Points

### DSS Web Interface
- Receives employee features
- Calls ML model for risk score
- Displays recommendations
- Logs decisions

### REST API Endpoints
- `/predict` - Get risk score for one employee
- `/batch_predict` - Score multiple employees
- `/explain` - SHAP explanations
- `/recommendation` - HR recommendations

### Database (Future)
- Employee features
- Prediction history
- Intervention outcomes
- Feedback loop

---

**Last Updated**: November 22, 2026  
**Audience**: Data Scientists, ML Engineers, System Architects

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
import joblib
import numpy as np
from pathlib import Path

app = FastAPI()

model = joblib.load("rf-model/turnover_model_with_mock.pkl")
EXPECTED_FEATURES = int(getattr(model, "n_features_in_", 0))
MODEL_FEATURE_NAMES = [str(name) for name in getattr(model, "feature_names_in_", [])]

# Canonical training schema (index order used during model training).
TRAINED_FEATURE_NAMES = [
    "career_growth",
    "compensation",
    "training",
    "management_support",
    "skill_match",
    "role_clarity",
    "major_match",
    "job_satisfaction",
    "organizational_commitment",
]

BASE_DIR = Path(__file__).resolve().parent
WEB_DIR = BASE_DIR.parent / "web"
MOCKUP_HTML = WEB_DIR / "index.html"
RECOMMENDATION_HTML = WEB_DIR / "recommendation.html"


def to_camel_case(name: str) -> str:
    parts = str(name).replace("-", "_").split("_")
    if not parts:
        return ""
    head = parts[0]
    tail = "".join(part[:1].upper() + part[1:] for part in parts[1:] if part)
    return f"{head}{tail}"


def resolved_model_feature_names() -> list[str]:
    # API request order is fixed to the training schema.
    return TRAINED_FEATURE_NAMES


RESOLVED_MODEL_FEATURE_NAMES = resolved_model_feature_names()
API_FEATURE_NAMES = [to_camel_case(name) for name in RESOLVED_MODEL_FEATURE_NAMES]
LOW_RISK_MAX = 0.35
HIGH_RISK_MIN = 0.60

def risk_level(prob):
    if prob < LOW_RISK_MAX:
        return "Low"
    elif prob < HIGH_RISK_MIN:
        return "Medium"
    else:
        return "High"


def to_feature_vector(data: dict) -> np.ndarray:
    # Accept either {'features': ...} or direct JSON object payload.
    raw_features = data.get("features", data)

    if not isinstance(raw_features, (dict, list)):
        raise HTTPException(
            status_code=422,
            detail=(
                "Invalid payload. Send a JSON object with feature keys or "
                "{'features': {...}} / {'features': [...]}"
            ),
        )

    if isinstance(raw_features, dict):
        values = []
        missing = []
        for model_name, api_name in zip(TRAINED_FEATURE_NAMES, API_FEATURE_NAMES):
            if api_name in raw_features:
                values.append(raw_features[api_name])
            elif model_name in raw_features:
                # Also allow snake_case model field names for convenience.
                values.append(raw_features[model_name])
            else:
                missing.append(api_name)

        if missing:
            raise HTTPException(
                status_code=400,
                detail={
                    "message": "Missing required feature fields.",
                    "missing": missing,
                    "expected_keys": API_FEATURE_NAMES,
                    "expected_model_keys": TRAINED_FEATURE_NAMES,
                },
            )

        raw_features = values

    if not isinstance(raw_features, list):
        raise HTTPException(
            status_code=422,
            detail="'features' must be either a JSON object or JSON array.",
        )

    try:
        features = [float(x) for x in raw_features]
    except (TypeError, ValueError):
        raise HTTPException(
            status_code=422,
            detail="All feature values must be numeric.",
        )

    if len(features) != len(TRAINED_FEATURE_NAMES):
        raise HTTPException(
            status_code=400,
            detail={
                "message": (
                    f"Input must contain {len(TRAINED_FEATURE_NAMES)} features "
                    f"in this order: {TRAINED_FEATURE_NAMES}."
                ),
                "expected_keys": API_FEATURE_NAMES,
                "expected_model_keys": TRAINED_FEATURE_NAMES,
            },
        )

    return np.array(features, dtype=float).reshape(1, -1)

@app.get("/")
def root():
    return {"message": "API is running"}


@app.get("/ui")
def ui_mockup():
    return FileResponse(MOCKUP_HTML)


@app.get("/recommendation")
def recommendation_page():
    return FileResponse(RECOMMENDATION_HTML)


@app.get("/model-info")
def model_info():
    return {
        "expected_features": EXPECTED_FEATURES,
        "trained_feature_names": TRAINED_FEATURE_NAMES,
        "request_feature_order": TRAINED_FEATURE_NAMES,
        "model_feature_names": RESOLVED_MODEL_FEATURE_NAMES,
        "model_internal_feature_names": MODEL_FEATURE_NAMES,
        "api_feature_names": API_FEATURE_NAMES,
        "risk_level_thresholds": {
            "low_lt": LOW_RISK_MAX,
            "medium_gte_and_lt": [LOW_RISK_MAX, HIGH_RISK_MIN],
            "high_gte": HIGH_RISK_MIN,
        },
        "request_example": {
            "features": {name: 0.0 for name in API_FEATURE_NAMES}
        },
        "request_example_ordered_array": {
            "features": [0.0 for _ in TRAINED_FEATURE_NAMES]
        },
    }

@app.post("/predict")
def predict(data: dict):
    features = to_feature_vector(data)

    prob = model.predict_proba(features)[0][1]

    return {
        "risk_score": float(prob),
        "risk_level": risk_level(prob)
    }


# careerGrowth: โอกาสเติบโตในสายอาชีพ
# jobSatisfaction: ความพึงพอใจในงาน
# organizationalCommitment: ความผูกพันต่อองค์กร
# compensation: ความพึงพอใจด้านค่าตอบแทน
# training: ความเพียงพอ/คุณภาพของการอบรม
# managementSupport: การสนับสนุนจากหัวหน้า/ผู้บริหาร
# skillMatch: งานตรงกับทักษะที่มี
# roleClarity: ความชัดเจนของบทบาทหน้าที่
# majorMatch: ความตรงระหว่างสาขาที่เรียนกับงาน
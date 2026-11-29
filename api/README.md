# 🌐 API - FastAPI Server

This folder contains the FastAPI application for serving the trained Random Forest model via REST API.

## 📝 Files

- **load_rf_model.py** - FastAPI application with model endpoints
- **run_rf_model.sh** - Bash script to start the API server

## 🚀 Starting the API

### From Root Directory (Recommended)
```bash
./run_api.sh
# or with custom port
./run_api.sh 8080
```

### From API Folder Directly
```bash
cd api && ./run_rf_model.sh
# or with custom port
cd api && ./run_rf_model.sh 8080
```

## 📡 API Endpoints

**Default port**: 8001

After starting, access:
- **Swagger UI** (Interactive docs): `http://localhost:8001/docs`
- **ReDoc** (Alternative docs): `http://localhost:8001/redoc`
- **Recommendation Page**: `http://localhost:8001/recommendation`

## 🔌 Available Endpoints

- `GET /` - Root endpoint
- `POST /predict` - Single prediction
- `POST /batch_predict` - Multiple predictions
- `POST /explain` - SHAP explanations
- `GET /recommendation` - HR recommendation interface

## 🧠 Model Details

- **Model**: Random Forest Classifier
- **Features**: 30 (preprocessed)
- **Performance**: AP = 0.5248 ± 0.0579
- **Source**: `../rf-model/turnover_model_with_mock.pkl`

## 🔄 Data Flow

```
load_rf_model.py (FastAPI)
  ↓
  ├→ Loads model from ../rf-model/
  ├→ Provides /predict endpoints
  ├→ Integrates with ../web/ frontend
  └→ Returns predictions & recommendations
```

## ⚙️ Configuration

**Default port**: 8001
**Auto-reload**: Enabled
**Host**: 127.0.0.1

To use a different port:
```bash
./run_rf_model.sh 8080
```

## 🧹 Cleanup

The script automatically:
- Stops any existing process on the target port
- Waits 1 second for cleanup
- Starts fresh FastAPI instance

## 🔗 Integration

- **Frontend**: `../web/recommendation.html` calls this API
- **Model Storage**: `../rf-model/turnover_model_with_mock.pkl`
- **Environment**: Uses `.venv` from root directory

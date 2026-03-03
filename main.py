from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_info import Patient
from models.predict import predict,MODEL_VERSION,model


app = FastAPI()


# simple endpoints used by load‑balancers/cluster managers
# during deployments to verify the service is live and ready
@app.get("/")
def home():
    return {"message": "Heart disease predictor API"}

@app.get('/health')
# a dedicated health check used by orchestration tools (e.g. Kubernetes)
def health_check():
    return {
        'status':'Ok',
        'version':MODEL_VERSION,
        'model_loaded': model is not None
        
    }

@app.post("/predict")
def predict_heart_disease(data: Patient):
    """Endpoint entry point for predictions. Returns the prediction dict
    directly so clients can access fields like ``diagnosis`` without
    unwrapping an extra layer.
    """
    try:
        return predict(data)  # FastAPI will automatically convert the dict
    except Exception as e:
        # let FastAPI generate a 500 response with the error message
        return JSONResponse(status_code=500, content={"detail": str(e)})
    


if __name__ == '__main__':
    # FastAPI applications are typically run with Uvicorn rather than
    # calling ``app.run`` directly. This makes the module usable both as a
    # standalone script and when imported by test harnesses or deployment
    # tooling.
    import uvicorn  # local import since it is only needed when running

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # useful during development
    )

from fastapi import FastAPI

app = FastAPI(
    title="TrustShield AI Backend",
    description="AI-powered Fraud Detection and Investigation System",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to TrustShield AI Backend",
        "status": "Running Successfully"
    }

@app.get("/health")
def health():
    return {
        "server": "Healthy",
        "database": "Not Connected Yet"
    }
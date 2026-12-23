from fastapi import FastAPI

app = FastAPI(
    title="Hana API",
    description="Music transcription engine",
    version="0.0.1"
)


@app.get("/")
async def root():
    return {
        "application": "Hana",
        "status": "running"
    }
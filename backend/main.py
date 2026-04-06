from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent import get_weather_agent, run_weather_query
import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="SkyCast Weather Agent API")

# Enable CORS for the frontend (Next.js)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Since this is a demo, allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class WeatherRequest(BaseModel):
    city: str

class WeatherResponse(BaseModel):
    city: str
    report: str
    status: str = "success"

@app.get("/")
async def root():
    return {"message": "Welcome to SkyCast Weather Agent API"}

@app.post("/weather", response_model=WeatherResponse)
async def get_weather(request: WeatherRequest):
    if not request.city.strip():
        raise HTTPException(status_code=400, detail="City name cannot be empty")
    
    try:
        # Run the agent to fetch weather
        report = run_weather_query(request.city)
        return WeatherResponse(city=request.city, report=report)
    except Exception as e:
        print(f"Error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

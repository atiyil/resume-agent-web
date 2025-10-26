import os
import asyncio
from pathlib import Path
from typing import Dict, List
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sse_starlette.sse import EventSourceResponse
from dotenv import load_dotenv
from agent import ResumeAgent
from monitor import ResumeMonitor
import json
import threading

load_dotenv()

app = FastAPI(title="AI Resume Screening Agent")

# Setup templates
templates = Jinja2Templates(directory="templates")

# Global agent and monitor
api_key = os.getenv("PERPLEXITY_API_KEY")
goal_count = int(os.getenv("GOAL_QUALIFIED_COUNT", 3))
min_score = int(os.getenv("GOAL_MIN_SCORE", 75))

if not api_key:
    raise ValueError("PERPLEXITY_API_KEY not found in environment variables")

agent = ResumeAgent(api_key, goal_count, min_score)
monitor = None

# SSE connections for real-time updates
sse_connections = []


async def broadcast_update(data: Dict):
    """Broadcast update to all SSE connections"""
    for queue in sse_connections:
        await queue.put(data)


def start_monitor():
    """Start the file monitor in a separate thread"""
    global monitor
    
    async def update_callback(result):
        await broadcast_update({"type": "resume_processed", "data": result})
    
    monitor = ResumeMonitor("resumes", agent, update_callback)
    
    # Process existing files
    monitor.process_existing_files()
    
    # Start monitoring
    monitor.start()


@app.on_event("startup")
async def startup_event():
    """Start monitor when app starts"""
    # Start monitor in background thread
    thread = threading.Thread(target=start_monitor, daemon=True)
    thread.start()


@app.on_event("shutdown")
async def shutdown_event():
    """Stop monitor when app shuts down"""
    if monitor:
        monitor.stop()


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    """Serve the main dashboard"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api/state")
async def get_state():
    """Get current agent state"""
    return JSONResponse(agent.get_current_state())


@app.get("/api/results")
async def get_results():
    """Get all results"""
    return JSONResponse(agent.get_all_results())


@app.post("/api/reset")
async def reset_agent():
    """Reset agent state"""
    # Delete state and results files
    state_file = Path("data/agent_state.json")
    results_file = Path("data/results.json")
    
    if state_file.exists():
        state_file.unlink()
    if results_file.exists():
        results_file.unlink()
    
    # Reinitialize agent
    global agent
    agent = ResumeAgent(api_key, goal_count, min_score)
    
    await broadcast_update({"type": "reset", "data": {}})
    
    return JSONResponse({"status": "reset complete"})


@app.get("/api/events")
async def event_stream(request: Request):
    """SSE endpoint for real-time updates"""
    queue = asyncio.Queue()
    sse_connections.append(queue)
    
    async def event_generator():
        try:
            # Send initial state
            yield {
                "event": "state",
                "data": json.dumps(agent.get_current_state())
            }
            
            # Send existing results
            yield {
                "event": "results",
                "data": json.dumps(agent.get_all_results())
            }
            
            # Stream updates
            while True:
                if await request.is_disconnected():
                    break
                
                try:
                    update = await asyncio.wait_for(queue.get(), timeout=30.0)
                    yield {
                        "event": update["type"],
                        "data": json.dumps(update["data"])
                    }
                except asyncio.TimeoutError:
                    # Send keepalive
                    yield {
                        "event": "ping",
                        "data": "{}"
                    }
        finally:
            sse_connections.remove(queue)
    
    return EventSourceResponse(event_generator())


if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("🤖 AI RESUME SCREENING AGENT")
    print("="*60)
    print(f"🎯 Goal: Find {goal_count} qualified candidates (score >= {min_score})")
    print(f"📁 Drop PDFs into: ./resumes/")
    print(f"🌐 Dashboard: http://localhost:8000")
    print("="*60 + "\n")
    
    uvicorn.run(app, host="0.0.0.0", port=8000)

import os
import asyncio
from pathlib import Path
from typing import Dict
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from sse_starlette.sse import EventSourceResponse
from dotenv import load_dotenv
from agent import ResumeAgent
from demo_controller import DemoController
import json

load_dotenv()

app = FastAPI(title="AI Resume Screening Agent - Web Demo")

# Setup templates
templates = Jinja2Templates(directory="templates")

# Global agent and demo controller
api_key = os.getenv("PERPLEXITY_API_KEY")
goal_count = int(os.getenv("GOAL_QUALIFIED_COUNT", 3))
min_score = int(os.getenv("GOAL_MIN_SCORE", 75))

if not api_key:
    raise ValueError("PERPLEXITY_API_KEY not found in environment variables")

agent = ResumeAgent(api_key, goal_count, min_score)
demo_controller = DemoController(agent)

# SSE connections for real-time updates
sse_connections = []


async def broadcast_update(data: Dict):
    """Broadcast update to all SSE connections"""
    for queue in sse_connections:
        await queue.put(data)


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    """Serve the main demo dashboard"""
    return templates.TemplateResponse("demo.html", {"request": request})


@app.get("/api/state")
async def get_state():
    """Get current agent state"""
    return JSONResponse(agent.get_current_state())


@app.get("/api/results")
async def get_results():
    """Get all results"""
    return JSONResponse(agent.get_all_results())


@app.get("/api/demo/status")
async def get_demo_status():
    """Get demo status"""
    return JSONResponse(demo_controller.get_status())


@app.post("/api/demo/start")
async def start_demo():
    """Start the automated demo"""
    # Run demo in background
    asyncio.create_task(demo_controller.run_demo(broadcast_update))
    return JSONResponse({"status": "demo_started"})


@app.post("/api/demo/stop")
async def stop_demo():
    """Stop the demo"""
    return JSONResponse(demo_controller.stop_demo())


@app.post("/api/demo/pause")
async def pause_demo():
    """Pause the demo"""
    return JSONResponse(demo_controller.pause_demo())


@app.post("/api/demo/resume")
async def resume_demo():
    """Resume the demo"""
    return JSONResponse(demo_controller.resume_demo())


@app.post("/api/demo/reset")
async def reset_demo():
    """Reset the demo"""
    result = demo_controller.reset_demo()
    await broadcast_update({"type": "reset", "data": {}})
    return JSONResponse(result)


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
                        "event": update.get("type", "update"),
                        "data": json.dumps(update.get("data", update))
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
    print("🤖 AI RESUME SCREENING AGENT - WEB DEMO")
    print("="*60)
    print(f"🎯 Goal: Find {goal_count} qualified candidates (score >= {min_score})")
    print(f"🌐 Demo Dashboard: http://localhost:8001")
    print(f"💡 Click 'Start Demo' button to begin automated screening")
    print("="*60 + "\n")
    
    uvicorn.run(app, host="0.0.0.0", port=8001)

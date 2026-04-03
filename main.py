from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import uvicorn
from core.runner import run_agent

app = FastAPI(
    title="Scrollhouse Agentic AI",
    description="3 production-ready agents automating Scrollhouse's broken operations",
    version="1.0.0"
)

class AgentRequest(BaseModel):
    data: dict

@app.get("/", tags=["Health"])
def health():
    return {
        "status": "running",
        "agents": {
            "PS-01": "Client Onboarding — /ps01",
            "PS-02": "Brief Pipeline — /ps02",
            "PS-03": "Approval Loop — /ps03",
            "PS-04": "Reporting (stub) — /ps04"
        }
    }

@app.post("/ps01", tags=["PS-01 Client Onboarding"])
def run_ps01(request: AgentRequest):
    from agents.ps01_onboarding import build_ps01_graph
    graph = build_ps01_graph()
    initial_state = {
        "ps_id": "PS-01",
        "status": "running",
        "input_data": request.data,
        "steps_completed": [],
        "errors": [],
        "flags": [],
        "output": {},
        "timestamp": datetime.now().isoformat(),
        "welcome_email_sent": False,
        "drive_folder_url": None,
        "notion_page_url": None,
        "airtable_record_id": None,
        **request.data
    }
    return run_agent(graph, initial_state, "PS-01")

@app.post("/ps02", tags=["PS-02 Brief Pipeline"])
def run_ps02(request: AgentRequest):
    from agents.ps02_brief_pipeline import build_ps02_graph
    graph = build_ps02_graph()
    initial_state = {
        "ps_id": "PS-02",
        "status": "running",
        "input_data": request.data,
        "steps_completed": [],
        "errors": [],
        "flags": [],
        "output": {},
        "timestamp": datetime.now().isoformat(),
        "brand_context": None,
        "internal_brief": None,
        "notion_brief_url": None,
        "scriptwriter_assigned": None,
        "ambiguity_flags": [],
        **request.data
    }
    return run_agent(graph, initial_state, "PS-02")

@app.post("/ps03", tags=["PS-03 Approval Loop"])
def run_ps03(request: AgentRequest):
    from agents.ps03_approval_loop import build_ps03_graph
    graph = build_ps03_graph()
    initial_state = {
        "ps_id": "PS-03",
        "status": "running",
        "input_data": request.data,
        "steps_completed": [],
        "errors": [],
        "flags": [],
        "output": {},
        "timestamp": datetime.now().isoformat(),
        "approval_status": "pending",
        "follow_up_count": 0,
        "revision_notes": None,
        "version_number": 1,
        "max_loops": 0,
        **request.data
    }
    return run_agent(graph, initial_state, "PS-03")

@app.post("/ps04", tags=["PS-04 Reporting (Stub)"])
def run_ps04(request: AgentRequest):
    from agents.ps04_reporting import ps04_reporting_agent
    return ps04_reporting_agent(request.data)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

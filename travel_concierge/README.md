# 🛵 Karnataka Scooter Trip Concierge

> **Kaggle Capstone Project** — AI Agents: Intensive Vibe Coding Course With Google  
> **Track:** Concierge Agents  
> **Built with:** Google Agent Development Kit (ADK)

A personal AI concierge for motorcyclists and scooter riders exploring the scenic
Western Ghats of Karnataka, India. The system helps riders plan routes, check weather
conditions, and get real-time road assistance — all through a conversational multi-agent interface.

## Architecture

```
travel_concierge (root — Router Agent)
├── 🌦️ weather_agent        → real-time ghat weather via Google Search
├── 🗺️ route_planner_agent  → scenic route search & ride itinerary
│   └── 📋 itinerary_agent  → compiles final ride plan (AgentTool)
└── 🏍️ ride_support_agent   → fuel stations, emergencies, road conditions
```

## ADK Concepts Demonstrated

| # | Concept | Where |
|---|---------|-------|
| 1 | **Multi-agent system** | Root agent routes to 3 specialized sub-agents by intent |
| 2 | **Google Search tool** | `weather_agent` uses `google_search` for real-time weather |
| 3 | **Custom Python tools** | `search_routes`, `get_route_details`, `find_fuel_stations`, etc. |
| 4 | **AgentTool** | `itinerary_agent` invoked as a tool from `route_planner_agent` |
| 5 | **Session state memory** | `memorize` / `recall` tools share state across all agents |
| 6 | **Security guardrails** | `disallow_transfer_*` on itinerary agent + geographic restriction (Karnataka only) |

## Setup

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# 2. Install ADK
pip install google-adk

# 3. Set your API key (get one free at https://aistudio.google.com/api-keys)
cp .env.example .env
# Edit .env and paste your key

# 4. Load env vars
export $(grep -v '^#' .env | xargs)       # Linux/Mac
# On Windows PowerShell, set them manually or use dotenv
```

## Run

```bash
# Web UI (recommended)
adk web .
# Open http://localhost:8000 → select 'travel_concierge'

# CLI mode
adk run travel_concierge
```

## Try These Prompts

```
What's the weather like on Agumbe Ghat today? Is it safe to ride?
```
```
I want to ride from Mangalore to Kudremukh this weekend. What routes do you have?
```
```
I'm on Charmadi Ghat right now. Where's the nearest fuel station?
```
```
Show me your emergency contacts — I want to save them before the ride.
```
```
Plan me a ride from Bengaluru to Coorg for next Saturday.
```

## Files

| File | What it demonstrates |
|------|---------------------|
| `agent.py` | Root agent routing by intent + geographic safety guardrail |
| `sub_agents/inspiration/agent.py` | Weather agent using `google_search` tool |
| `sub_agents/planning/agent.py` | Route planner with `AgentTool` + `disallow_transfer_*` |
| `sub_agents/in_trip/agent.py` | Ride support agent with safety-first design |
| `tools/routes.py` | Mocked scenic route search tools |
| `tools/ride_support.py` | Mocked fuel/emergency/road-condition tools |
| `tools/memory.py` | Cross-agent session state memory |

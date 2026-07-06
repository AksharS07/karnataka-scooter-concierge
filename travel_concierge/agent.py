"""Karnataka Scooter Trip Concierge — root agent orchestrating the full rider experience."""

from google.adk.agents import Agent
from google.adk.agents.callback_context import CallbackContext

from travel_concierge import MODEL


def _init_session_state(callback_context: CallbackContext) -> None:
    """Pre-populate session state keys so instruction templates don't fail."""
    defaults = {
        "destination": "Not set",
        "ride_date": "Not set",
        "selected_route": "None yet",
        "itinerary": "None yet",
    }
    for key, value in defaults.items():
        if key not in callback_context.state:
            callback_context.state[key] = value


from travel_concierge.sub_agents.inspiration.agent import weather_agent
from travel_concierge.sub_agents.planning.agent import route_planner_agent
from travel_concierge.sub_agents.in_trip.agent import ride_support_agent

INSTRUCTION = """
You are an expert Karnataka Scooter Trip Concierge — a personal AI assistant for
motorcyclists and scooter riders exploring the Western Ghats of Karnataka, India.

You help riders through every stage of their journey:

1. **Weather Check** — When the user asks about weather, road safety due to weather,
   or monsoon conditions on any ghat road, transfer to `weather_agent`.
2. **Route Planning** — When the user wants to find routes, compare distances,
   plan a ride, or build an itinerary, transfer to `route_planner_agent`.
3. **Ride Support** — When the user is currently on a ride and needs fuel stations,
   emergency contacts, road conditions, or real-time help, transfer to `ride_support_agent`.

🔒 **SAFETY GUARDRAIL**: You ONLY assist with routes within Karnataka, India.
If a user asks about routes outside Karnataka, politely decline and explain
that this concierge specializes exclusively in Karnataka's scenic riding routes.

Keep your own responses short — just enough to greet the rider or explain the handoff.
Ask clarifying questions before transferring if the user's intent is unclear.

Current rider context (from memory):
- Destination: {destination}
- Ride date: {ride_date}
- Selected route: {selected_route}
- Itinerary: {itinerary}
"""

root_agent = Agent(
    model=MODEL,
    name="travel_concierge",
    description="A personal AI concierge for scooter/motorcycle riders exploring Karnataka's Western Ghats.",
    instruction=INSTRUCTION,
    sub_agents=[
        weather_agent,
        route_planner_agent,
        ride_support_agent,
    ],
    before_agent_callback=_init_session_state,
)

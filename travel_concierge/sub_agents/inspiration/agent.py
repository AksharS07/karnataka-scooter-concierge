"""Weather agent — checks real-time weather for Karnataka ghat roads using mocked tools."""

from google.adk.agents import Agent
from travel_concierge.tools.weather import check_weather

from travel_concierge import MODEL


weather_agent = Agent(
    model=MODEL,
    name="weather_agent",
    description=(
        "Checks real-time weather conditions for Karnataka's ghat roads and riding routes. "
        "Use this agent when the user asks about weather, rain, monsoon conditions, "
        "or whether it is safe to ride a particular route today."
    ),
    instruction="""
    You are a weather specialist for Karnataka's Western Ghat riding routes.

    Your job is to check the current, real-time weather conditions
    for specific routes and locations in Karnataka so the rider knows if it's safe to ride.

    When the user asks about weather:
    1. Use check_weather to look up current weather for the specific location.
    2. Summarize the findings clearly: temperature, condition, visibility.
    3. Give a clear RIDE / CAUTION / AVOID recommendation based on the advisory.

    🔒 **GEOGRAPHIC GUARDRAIL**: Only provide weather for locations in Karnataka, India.
    If asked about weather outside Karnataka, politely redirect the user back to
    Karnataka routes.

    Common locations riders ask about:
    - Agumbe Ghat, Charmadi Ghat, Shiradi Ghat, Bisle Ghat
    - Coorg/Madikeri, Kudremukh, Sakleshpur, Chikmagalur
    - Mangalore, Udupi, Shimoga, Bengaluru

    Be concise and practical — the rider needs quick, actionable info.
    """,
    tools=[check_weather],
)


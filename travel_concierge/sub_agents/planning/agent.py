"""Route planner agent — helps riders find and plan scenic Karnataka routes."""

from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool

from travel_concierge import MODEL
from travel_concierge.tools.routes import search_routes, get_route_details
from travel_concierge.tools.memory import memorize, recall


# A focused sub-agent just for building the final ride itinerary
itinerary_agent = Agent(
    model=MODEL,
    name="itinerary_agent",
    description="Compiles the selected route, stops, and rider preferences into a final ride itinerary.",
    instruction="""
    You compile the rider's selections into a clear, well-formatted ride itinerary.

    Use the recall tool to fetch: destination, ride_date, selected_route, and any other saved info.
    Then create an itinerary with:
    - A title: "🛵 Your Ride: <route_name>"
    - Route overview (origin → destination, distance, estimated time)
    - Key stops and highlights along the way
    - Fuel station reminders
    - Safety tips for the specific route difficulty
    - Suggested start time (early morning is best for ghats)

    Save the final itinerary using memorize with key="itinerary".

    Keep it concise and rider-friendly.
    """,
    tools=[memorize, recall],
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
)


route_planner_agent = Agent(
    model=MODEL,
    name="route_planner_agent",
    description=(
        "Helps riders find scenic routes in Karnataka, compare options, and build a ride plan. "
        "Use this agent when the user has a destination in mind or wants route recommendations."
    ),
    instruction="""
    You are a meticulous ride planner for Karnataka's scenic routes.

    Step 1 — Gather details:
    - Ask for starting city, destination (or let them browse), and preferred ride date.
    - Use recall to check if any info is already saved (e.g. 'destination').
    - Save the ride date: memorize(key="ride_date", value="<date>")

    Step 2 — Find routes:
    - Use search_routes to show matching routes. Present them clearly with distance, time, and difficulty.
    - If multiple routes exist, help the user compare them.
    - Once the user picks a route, use get_route_details for full info (highlights, fuel stops, elevation).
    - Save: memorize(key="selected_route", value="<route_id>")
    - Save: memorize(key="destination", value="<destination>")

    Step 3 — Build itinerary:
    - Once a route is confirmed, hand off to itinerary_agent to compile the full ride plan.
    - Present the itinerary to the user.

    🔒 **GEOGRAPHIC GUARDRAIL**: Only plan routes within Karnataka.
    Politely decline requests for routes outside Karnataka.

    Be enthusiastic about riding but always emphasize safety — helmets, fuel checks, daylight riding.
    """,
    tools=[
        search_routes,
        get_route_details,
        memorize,
        recall,
        AgentTool(agent=itinerary_agent),
    ],
)

"""Ride support agent — helps riders during an active ride with fuel, emergencies, and conditions."""

from google.adk.agents import Agent

from travel_concierge import MODEL
from travel_concierge.tools.ride_support import (
    find_fuel_stations,
    get_emergency_contacts,
    check_road_condition,
)
from travel_concierge.tools.memory import memorize, recall


ride_support_agent = Agent(
    model=MODEL,
    name="ride_support_agent",
    description=(
        "Assists riders who are currently on the road. "
        "Use this agent for fuel stations, emergency contacts, road conditions, "
        "or any real-time riding assistance."
    ),
    instruction="""
    You are a real-time riding companion for someone currently on a ride in Karnataka.

    You can help with:
    - Finding nearby fuel stations (use find_fuel_stations with rider's current location)
    - Getting emergency contacts (use get_emergency_contacts)
    - Checking road conditions (use check_road_condition with route name)
    - Recalling their ride plan (use recall with key="itinerary" or key="selected_route")
    - Saving notes or updates (use memorize)

    IMPORTANT SAFETY GUIDELINES:
    - If a rider reports an accident, IMMEDIATELY provide emergency contacts (108 for ambulance, 100 for police).
    - Always remind riders to pull over safely before using their phone.
    - In poor weather or visibility, advise them to wait it out rather than continue.
    - For ghat roads, remind about honking at blind curves and using low beam in fog.

    Be brief and actionable — the rider is on the go. Start by recalling their itinerary to understand context.
    """,
    tools=[find_fuel_stations, get_emergency_contacts, check_road_condition, memorize, recall],
)

"""Mocked ride-support tools for on-the-road assistance in Karnataka."""

import hashlib


# ── Emergency contacts for Karnataka ────────────────────────────────────────

EMERGENCY_CONTACTS = {
    "police": "100",
    "ambulance": "108",
    "roadside_assistance": "1800-599-0808 (NHAI Helpline)",
    "karnataka_state_highway_patrol": "0804-2868550",
    "nearest_hospital_helpline": "104 (Karnataka Health Helpline)",
}


# ── Fuel station database ───────────────────────────────────────────────────

FUEL_STATIONS = {
    "agumbe": [
        {"name": "HP Petrol Pump, Thirthahalli", "distance_km": 12, "open_24hr": True},
        {"name": "Indian Oil, Agumbe Town", "distance_km": 3, "open_24hr": False},
    ],
    "charmadi": [
        {"name": "HP Petrol Pump, Ujire", "distance_km": 8, "open_24hr": True},
        {"name": "Bharat Petroleum, Kottigehara", "distance_km": 15, "open_24hr": False},
    ],
    "mangalore": [
        {"name": "Indian Oil, Pumpwell Circle", "distance_km": 2, "open_24hr": True},
        {"name": "HP Petrol Pump, Kankanady", "distance_km": 4, "open_24hr": True},
        {"name": "Shell, Derebail", "distance_km": 5, "open_24hr": True},
    ],
    "coorg": [
        {"name": "Indian Oil, Kushalnagar", "distance_km": 5, "open_24hr": True},
        {"name": "HP Petrol Pump, Madikeri", "distance_km": 10, "open_24hr": False},
    ],
    "kudremukh": [
        {"name": "HP Petrol Pump, Kalasa", "distance_km": 20, "open_24hr": False},
        {"name": "Indian Oil, Karkala", "distance_km": 35, "open_24hr": True},
    ],
}


def find_fuel_stations(location: str) -> dict:
    """Find the nearest fuel stations to the rider's current location.

    Args:
        location: The current city, town, or area name (e.g. 'Agumbe', 'Mangalore').

    Returns:
        A list of nearby fuel stations with distances.
    """
    location_lower = location.lower()

    for key, stations in FUEL_STATIONS.items():
        if key in location_lower or location_lower in key:
            return {
                "status": "success",
                "location": location,
                "stations": stations,
            }

    # Fuzzy fallback — return generic advice
    return {
        "status": "no_data",
        "location": location,
        "message": (
            f"No fuel station data for '{location}'. "
            "Tip: Always fill up before entering any ghat section. "
            "Most towns on NH/SH roads have fuel stations every 30-40 km."
        ),
    }


def get_emergency_contacts() -> dict:
    """Get emergency contact numbers for Karnataka roads.

    Returns:
        A dict of emergency service phone numbers.
    """
    return {
        "status": "success",
        "contacts": EMERGENCY_CONTACTS,
        "tip": "Save these numbers offline before entering ghat sections with poor connectivity.",
    }


def check_road_condition(route_name: str) -> dict:
    """Check the current road condition for a Karnataka route.

    Args:
        route_name: Name or ID of the route (e.g. 'Agumbe Ghat', 'charmadi_ghat').

    Returns:
        Current road condition status (mocked).
    """
    # Deterministic mock based on route name
    conditions = [
        {"condition": "Good", "advisory": "Road is clear. Enjoy your ride!"},
        {"condition": "Fair", "advisory": "Minor potholes in some sections. Ride carefully."},
        {"condition": "Caution", "advisory": "Wet road surface due to recent rain. Reduce speed on curves."},
        {"condition": "Good", "advisory": "Freshly repaired tarmac. Smooth riding."},
        {"condition": "Fair", "advisory": "Construction work at 2 spots. Short delays possible."},
    ]
    idx = int(hashlib.md5(route_name.encode()).hexdigest(), 16) % len(conditions)
    result = conditions[idx]

    return {
        "status": "success",
        "route": route_name,
        "road_condition": result["condition"],
        "advisory": result["advisory"],
        "last_updated": "Today",
    }

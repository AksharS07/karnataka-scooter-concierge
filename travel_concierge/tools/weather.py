"""Mocked weather check tool for Karnataka routes."""

import hashlib

def check_weather(location: str) -> dict:
    """Check the real-time weather conditions for a riding location or route.

    Args:
        location: The city, ghat, or route name (e.g., 'Agumbe Ghat', 'Mangalore').

    Returns:
        The current weather conditions and a safety advisory.
    """
    conditions = [
        {"temp": "22°C", "condition": "Heavy Rain", "visibility": "Poor", "advisory": "AVOID RIDING"},
        {"temp": "28°C", "condition": "Sunny", "visibility": "Excellent", "advisory": "RIDE"},
        {"temp": "24°C", "condition": "Light Drizzle", "visibility": "Moderate", "advisory": "CAUTION"},
        {"temp": "18°C", "condition": "Thick Fog", "visibility": "Very Poor", "advisory": "AVOID RIDING"},
        {"temp": "26°C", "condition": "Cloudy", "visibility": "Good", "advisory": "RIDE"},
    ]
    
    # Deterministic mock based on location name
    idx = int(hashlib.md5(location.lower().encode()).hexdigest(), 16) % len(conditions)
    result = conditions[idx]
    
    return {
        "status": "success",
        "location": location,
        "temperature": result["temp"],
        "condition": result["condition"],
        "visibility": result["visibility"],
        "recommendation": result["advisory"]
    }

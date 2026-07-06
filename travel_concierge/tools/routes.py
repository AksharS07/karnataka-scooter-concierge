"""Mocked Karnataka scooter-route search and detail tools."""


# ── Hardcoded scenic routes across Karnataka's Western Ghats ────────────────

ROUTES_DB = {
    "agumbe_ghat": {
        "route_id": "agumbe_ghat",
        "name": "Agumbe Ghat Road",
        "origin": "Shimoga",
        "destination": "Udupi",
        "distance_km": 90,
        "est_time_hrs": 3.0,
        "difficulty": "Hard",
        "highlights": [
            "Agumbe Sunset Point",
            "Barkana Falls viewpoint",
            "Dense rainforest canopy",
            "14 hairpin bends",
        ],
        "fuel_stations": ["Thirthahalli (km 25)", "Agumbe town (km 55)"],
        "best_season": "Oct–Feb (avoid monsoon: Jun–Sep)",
        "elevation_range": "50m – 645m",
    },
    "charmadi_ghat": {
        "route_id": "charmadi_ghat",
        "name": "Charmadi Ghat",
        "origin": "Mangalore",
        "destination": "Chikmagalur",
        "distance_km": 130,
        "est_time_hrs": 4.0,
        "difficulty": "Hard",
        "highlights": [
            "Breathtaking valley views",
            "Ombattu Gudda peak nearby",
            "Coffee plantation stretch",
            "Winding mountain road",
        ],
        "fuel_stations": ["Ujire (km 40)", "Kottigehara (km 90)"],
        "best_season": "Oct–Mar",
        "elevation_range": "50m – 1050m",
    },
    "kudremukh": {
        "route_id": "kudremukh",
        "name": "Udupi to Kudremukh",
        "origin": "Udupi",
        "destination": "Kudremukh",
        "distance_km": 100,
        "est_time_hrs": 3.5,
        "difficulty": "Medium",
        "highlights": [
            "Kudremukh National Park",
            "Hanuman Gundi Falls",
            "Lush green shola grasslands",
            "Horse-face peak views",
        ],
        "fuel_stations": ["Karkala (km 30)", "Kalasa (km 70)"],
        "best_season": "Oct–Feb",
        "elevation_range": "100m – 1894m",
    },
    "dharmasthala": {
        "route_id": "dharmasthala",
        "name": "Moodbidri to Dharmasthala",
        "origin": "Moodbidri",
        "destination": "Dharmasthala",
        "distance_km": 75,
        "est_time_hrs": 2.0,
        "difficulty": "Easy",
        "highlights": [
            "1000 Pillars Jain Temple (Moodbidri)",
            "Dharmasthala Manjunatha Temple",
            "Scenic paddy fields",
            "Light forest cover",
        ],
        "fuel_stations": ["Belthangady (km 40)"],
        "best_season": "Year-round",
        "elevation_range": "80m – 300m",
    },
    "coorg_loop": {
        "route_id": "coorg_loop",
        "name": "Bengaluru to Coorg",
        "origin": "Bengaluru",
        "destination": "Madikeri",
        "distance_km": 265,
        "est_time_hrs": 6.5,
        "difficulty": "Medium",
        "highlights": [
            "Mysore Palace pit stop",
            "Abbey Falls",
            "Raja's Seat sunset point",
            "Coffee estate roads",
        ],
        "fuel_stations": [
            "Ramanagara (km 50)",
            "Mandya (km 100)",
            "Hunsur (km 170)",
            "Kushalnagar (km 220)",
        ],
        "best_season": "Sep–Mar",
        "elevation_range": "750m – 1525m",
    },
    "sakleshpur_ghat": {
        "route_id": "sakleshpur_ghat",
        "name": "Sakleshpur to Mangalore (Shiradi Ghat)",
        "origin": "Sakleshpur",
        "destination": "Mangalore",
        "distance_km": 120,
        "est_time_hrs": 3.5,
        "difficulty": "Hard",
        "highlights": [
            "Shiradi Ghat hairpins",
            "Bisle Ghat viewpoint detour",
            "Tropical forest canopy",
            "River crossings",
        ],
        "fuel_stations": ["Gundya (km 40)", "Uppinangady (km 80)"],
        "best_season": "Oct–Feb (road closures in monsoon)",
        "elevation_range": "50m – 950m",
    },
    "mangalore_coorg": {
        "route_id": "mangalore_coorg",
        "name": "Mangalore to Coorg (via Sampaje Ghat)",
        "origin": "Mangalore",
        "destination": "Coorg",
        "distance_km": 140,
        "est_time_hrs": 3.5,
        "difficulty": "Medium",
        "highlights": [
            "Sampaje Ghat winding roads",
            "Madikeri Fort",
            "Lush coffee plantations",
            "Scenic Payaswini river views",
        ],
        "fuel_stations": ["Sullia (km 80)", "Sampaje (km 110)"],
        "best_season": "Oct–Mar",
        "elevation_range": "20m – 1150m",
    },
}


def search_routes(origin: str, destination: str = "") -> dict:
    """Search for scenic scooter/motorcycle routes in Karnataka.

    Args:
        origin: Starting city or town (e.g. 'Mangalore', 'Bengaluru').
        destination: Optional destination city. Leave empty to see all routes from origin.

    Returns:
        A list of matching scenic routes with distance, time, and difficulty.
    """
    origin_lower = origin.lower()
    dest_lower = destination.lower() if destination else ""

    matches = []
    for route in ROUTES_DB.values():
        origin_match = origin_lower in route["origin"].lower()
        dest_match = (not dest_lower) or dest_lower in route["destination"].lower()
        # Also check reverse direction
        reverse_origin = origin_lower in route["destination"].lower()
        reverse_dest = (not dest_lower) or dest_lower in route["origin"].lower()

        if (origin_match and dest_match) or (reverse_origin and reverse_dest):
            matches.append({
                "route_id": route["route_id"],
                "name": route["name"],
                "origin": route["origin"],
                "destination": route["destination"],
                "distance_km": route["distance_km"],
                "est_time_hrs": route["est_time_hrs"],
                "difficulty": route["difficulty"],
                "best_season": route["best_season"],
            })

    if not matches:
        # Return all routes as suggestions
        matches = [
            {
                "route_id": r["route_id"],
                "name": r["name"],
                "origin": r["origin"],
                "destination": r["destination"],
                "distance_km": r["distance_km"],
                "est_time_hrs": r["est_time_hrs"],
                "difficulty": r["difficulty"],
                "best_season": r["best_season"],
            }
            for r in ROUTES_DB.values()
        ]
        return {
            "status": "no_exact_match",
            "message": f"No exact route found from '{origin}'. Here are all available Karnataka routes:",
            "routes": matches,
        }

    return {"status": "success", "routes": matches}


def get_route_details(route_id: str) -> dict:
    """Get detailed information about a specific route including highlights and fuel stations.

    Args:
        route_id: The route ID (e.g. 'agumbe_ghat', 'coorg_loop').

    Returns:
        Full route details including highlights, fuel stations, and elevation.
    """
    route = ROUTES_DB.get(route_id)
    if not route:
        return {
            "status": "not_found",
            "message": f"Route '{route_id}' not found. Available routes: {list(ROUTES_DB.keys())}",
        }
    return {"status": "success", "route": route}

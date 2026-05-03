import json

def agent_decision(disaster):
    """
    Simulates an Agentic AI workflow. 
    An autonomous agent takes the environment state (disaster) and decides on a structured action plan,
    potentially calling other tools (simulated here as a JSON response).
    """
    
    base_plan = {
        "status": "CRITICAL",
        "primary_directive": "Ensure human safety",
        "assigned_teams": []
    }

    if disaster.lower() == "flood":
        base_plan["primary_directive"] = "Evacuate low-lying areas and dispatch rescue boats."
        base_plan["assigned_teams"] = ["Water Rescue", "Medical Support", "Shelter Coordination"]
        base_plan["tools_invoked"] = ["WaterLevelSensorAPI", "EmergencyBroadcastSystem"]
        
    elif disaster.lower() == "fire":
        base_plan["primary_directive"] = "Contain the blaze and evacuate a 2-mile radius."
        base_plan["assigned_teams"] = ["Fire Department", "Aerial Water Bombers", "Traffic Control"]
        base_plan["tools_invoked"] = ["WindDirectionAPI", "EvacuationSiren"]
        
    elif disaster.lower() == "earthquake":
        base_plan["primary_directive"] = "Search and rescue in collapsed structures."
        base_plan["assigned_teams"] = ["Urban Search & Rescue", "Heavy Equipment Operators", "Medical Triage"]
        base_plan["tools_invoked"] = ["SeismicActivityMonitor", "DroneReconnaissance"]
    else:
        base_plan["primary_directive"] = "Assess the situation and await further data."
        base_plan["assigned_teams"] = ["Recon Team"]
        base_plan["tools_invoked"] = []

    # The agent returns a structured JSON payload representing its decisions
    return json.dumps(base_plan)
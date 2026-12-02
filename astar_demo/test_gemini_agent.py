
from gemini_agent import GeminiAgent

agent = GeminiAgent()

sample_context = {
    "mission_event": {
        "event": "Investigate detected vehicle",
        "target": (20, 15),
        "priority": 2
    },
    "uavs": [
        {
            "uav_id": "UAV-1",
            "battery": 90,
            "distance": 12,
            "status": "AVAILABLE"
        },
        {
            "uav_id": "UAV-2",
            "battery": 45,
            "distance": 8,
            "status": "AVAILABLE"
        },
        {
            "uav_id": "UAV-3",
            "battery": 20,
            "distance": 5,
            "status": "ON_MISSION"
        }
    ]
}

result = agent.analyze_mission(sample_context)

print("\n--- GEMINI AGENT RESPONSE ---")
print(result)

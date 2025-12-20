from logger import log_event
import json

def run_agent(request: dict):
    dry_run = request.get("dry_run", True)
    user_message = request["messages"][0][1]

    if dry_run:
        print("DRY RUN MODE: No functions will be executed.")
        simulated_output = {
            "patient_id": "PATIENT123",
            "appointment": {
                "appointment_id": "SIMULATED-UUID-123",
                "specialty": "Cardiology",
                "date": "2025-12-26",
                "status": "CONFIRMED"
            },
            "insurance": {
                "eligible": True,
                "provider": "BlueCross"
            }
        }
        log_event("dry_run_request", simulated_output)
        return simulated_output
    else:
        # Here you can call agent.invoke(...) if you have quota
        response = agent.invoke({
            "messages": [("user", user_message)],
            "dry_run": False
        })
        log_event("agent_response", response)
        return response

if __name__ == "__main__":
    request = {
        "messages": [
            ("user", "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility")
        ],
        "dry_run": True  # simulate without API calls
    }

    result = run_agent(request)
    print("AGENT RESPONSE:")
    print(json.dumps(result, indent=2))

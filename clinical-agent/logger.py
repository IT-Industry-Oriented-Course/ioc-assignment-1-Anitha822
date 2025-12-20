# logger.py
import json
from datetime import datetime

def log_event(event: str, data: dict):
    """
    Logs an event with a timestamp and structured data for audit purposes.

    Args:
        event (str): The name/type of the event (e.g., 'search_patient', 'book_appointment').
        data (dict): The associated data to log (tool outputs, user input, etc.).
    """
    log = {
        "timestamp": datetime.utcnow().isoformat() + "Z",  # UTC ISO format
        "event": event,
        "data": data
    }
    print(json.dumps(log, indent=2))

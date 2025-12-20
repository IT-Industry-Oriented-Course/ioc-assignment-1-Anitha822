# tools.py
from schemas import Patient, InsuranceEligibility, AppointmentConfirmation
from datetime import datetime, timedelta
import uuid
from langchain_core.tools import tool
from logger import log_event

# --- Tools for Clinical Workflow Agent ---

@tool
def search_patient_tool(name: str):
    """Search for a patient by name and return the patient ID and name."""
    result = Patient(patient_id="PATIENT123", name=name)
    log_event("search_patient", result.model_dump())
    return result.model_dump()

@tool
def check_insurance_eligibility_tool(patient_id: str):
    """Check whether a patient is eligible for insurance and return details."""
    result = InsuranceEligibility(
        patient_id=patient_id,
        eligible=True,           # Example eligibility
        provider="BlueCross"     # Example provider
    )
    log_event("insurance_check", result.model_dump())
    return result.model_dump()

@tool
def find_available_slots_tool(specialty: str):
    """Return available appointment slots (next 8 hours) for a given specialty."""
    now = datetime.now()
    slots = [(now + timedelta(hours=i)).strftime("%Y-%m-%d %H:%M") for i in range(1, 9)]
    log_event("find_slots", {"specialty": specialty, "slots": slots})
    return {"slots": slots}

@tool
def book_appointment_tool(patient_id: str, specialty: str, date_str: str):
    """Book an appointment for a patient with a specialist on a given date."""
    if not patient_id or not specialty or not date_str:
        return {"error": "Missing required fields"}
    appointment = AppointmentConfirmation(
        appointment_id=str(uuid.uuid4()),
        patient_id=patient_id,
        specialty=specialty,
        date=datetime.strptime(date_str, "%Y-%m-%d").date(),
        status="CONFIRMED"
    )
    log_event("book_appointment", appointment.model_dump())
    return appointment.model_dump()


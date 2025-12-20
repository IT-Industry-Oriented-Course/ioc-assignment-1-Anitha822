# agent.py
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from langchain_core.tools import tool
import tools
from logger import log_event

# --- Wrap tools with logging and add docstrings ---

@tool
def search_patient_tool(name: str):
    """Search for a patient by name and return their patient ID and name."""
    result = tools.search_patient(name)
    log_event("search_patient", result.model_dump())
    return result.model_dump()

@tool
def check_insurance_eligibility_tool(patient_id: str):
    """Check whether a patient is eligible for insurance and return eligibility and provider."""
    result = tools.check_insurance_eligibility(patient_id)
    log_event("insurance_check", result.model_dump())
    return result.model_dump()

@tool
def find_available_slots_tool(specialty: str):
    """Return the next available appointment slots for a given specialty."""
    slots = tools.find_available_slots(specialty)
    log_event("find_slots", {"specialty": specialty, "slots": slots})
    return {"slots": slots}

@tool
def book_appointment_tool(patient_id: str, specialty: str, date: str):
    """Book an appointment for a patient with a specialist on a given date and return confirmation."""
    if not patient_id or not specialty or not date:
        return {"error": "Missing required fields"}
    result = tools.book_appointment(patient_id, specialty, date)
    log_event("book_appointment", result.model_dump())
    return result.model_dump()

# --- Initialize LLM agent ---
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

agent = create_react_agent(
    llm,
    tools=[
        search_patient_tool,
        check_insurance_eligibility_tool,
        find_available_slots_tool,
        book_appointment_tool
    ]
)


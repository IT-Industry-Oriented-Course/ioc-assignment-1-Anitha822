from pydantic import BaseModel
from datetime import date
from typing import List

class Patient(BaseModel):
    patient_id: str
    name: str

class InsuranceEligibility(BaseModel):
    patient_id: str
    eligible: bool
    provider: str

class AppointmentRequest(BaseModel):
    patient_id: str
    specialty: str
    date: date

class AppointmentConfirmation(BaseModel):
    appointment_id: str
    patient_id: str
    specialty: str
    date: date
    status: str


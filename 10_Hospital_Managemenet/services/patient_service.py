
from models.patient import Patient
from utils.file_handler import read_file, write_file
from utils.validator import validate_age
import os

# File path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

APPOINTMENT_FILE = os.path.join(BASE_DIR, "data", "appointments.json")
# PATIENT_FILE = "data/patients.json"


def add_patient():
    try:
        pid = input("Enter Patient ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        gender = input("Enter Gender: ")

        validate_age(age)

        patients = read_file(PATIENT_FILE)

        patient = Patient(pid, name, age, gender)

        patients.append(patient.to_dict())

        write_file(PATIENT_FILE, patients)

        print("Patient Added Successfully!")

    except ValueError as e:
        print("Error:", e)


def view_patients():
    patients = read_file(PATIENT_FILE)

    if not patients:
        print("No patients found!")
        return

    print("\nID         Name                 Age   Gender")
    print("-" * 50)

    for p in patients:
        print(
            f"{p['patient_id']:<10}"
            f"{p['name']:<21}"
            f"{p['age']:<6}"
            f"{p['gender']:<10}"
        )

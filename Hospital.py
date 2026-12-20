import threading
import time

# Custom Exception Class 
class PatientValidationError(Exception):
  pass

# 1. Patient Class
class Patient:

  def __init__(self, patient_id, patient_name, disease_name):
    # 5. Exception Handling / Input Validation
    if not str(patient_id).strip().isdigit():
      raise PatientValidationError("Error: Patient ID must be numeric.")

    if not patient_name or not str(patient_name).strip():
      raise PatientValidationError("Error: Patient Name cannot be empty.")

    if not disease_name or not str(disease_name).strip():
      raise PatientValidationError("Error: Disease Name cannot be empty.")

    self.patient_id = int(patient_id)
    self.patient_name = patient_name.strip()
    self.disease_name = disease_name.strip()

def register_patient(patient):
  print(f"[Registration Thread] Starting registration...")
  time.sleep(1)  
  print("\n--- Patient Registered Successfully ---")
  print(f"Patient ID   : {patient.patient_id}")
  print(f"Patient Name : {patient.patient_name}")
  print(f"Disease Name : {patient.disease_name}")
  print("---------------------------------------\n")


def consult_patient(patient):
  print(
      f"[Consultation Thread] Preparing consultation for {patient.patient_name}..."
  )
  time.sleep(1.5)  
  print(
      f"[Consultation Status] Dr. Sharma has completed the consultation for"
      f" {patient.patient_name} (ID: {patient.patient_id}) regarding"
      f" {patient.disease_name}."
  )


# Main Execution Block
def main():
  try:
    print("=== Hospital Patient Management System ===")
    p_id = input("Enter Patient ID: ")
    p_name = input("Enter Patient Name: ")
    disease = input("Enter Disease Name: ")
    patient = Patient(p_id, p_name, disease)


    reg_thread = threading.Thread(target=register_patient, args=(patient,))
    cons_thread = threading.Thread(target=consult_patient, args=(patient,))

    # Start Registration Thread 
    reg_thread.start()
    reg_thread.join()

    # Start Consultation Thread 
    cons_thread.start()
    cons_thread.join()

    print("\nProcess completed successfully.")

  except PatientValidationError as e:
    print(f"\nValidation Failed! {e}")
  except Exception as e:
    print(f"\nAn unexpected error occurred: {e}")


if __name__ == "__main__":
  main()
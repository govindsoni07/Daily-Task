
import threading

class Patient:
    def __init__(self, pid, name, disease):
        self.pid = pid
        self.name = name
        self.disease = disease

    def registration(self):
        print("\n--- Patient Registration ---")
        print("Patient ID:", self.pid)
        print("Patient Name:", self.name)
        print("Disease:", self.disease)

    def consultation(self):
        print("\nConsultation is in progress...")
        print("Patient", self.name, "is ready for consultation.")


try:
    pid = input("Enter Patient ID: ")

    if not pid.isdigit():
        raise ValueError("Patient ID must be numeric")

    name = input("Enter Patient Name: ")

    if name == "":
        raise ValueError("Patient Name cannot be empty")

    disease = input("Enter Disease Name: ")

    if disease == "":
        raise ValueError("Disease Name cannot be empty")

    p = Patient(pid, name, disease)

    t1 = threading.Thread(target=p.registration)
    t2 = threading.Thread(target=p.consultation)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

except ValueError as e:
    print("Error:", e)

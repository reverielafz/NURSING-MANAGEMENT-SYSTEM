def main():
    system = NursingManagementSystem()

    while True:
        print("\n===== NURSING MANAGEMENT SYSTEM =====")
        print("1. Add Patient")
        print("2. View Patient Details")
        print("3. Assign Medicine Schedule")
        print("4. Delete Patient")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            system.add_patient()

        elif choice == '2':
            system.search_patient()

        elif choice == '3':
            system.assign_medicine()

        elif choice == '4':
            system.delete_patient()

        elif choice == '5':
            print("Exiting the system.")
            break

        else:
            print("Invalid choice. Please try again.")


class Patient:


    def __init__(self,name, age, gender, disease, pid):
        
        self.name = name
        self.age = age
        self.gender = gender
        self.pid = pid
        self.disease = disease
        self.medicines=[]

    def view_patient_details(self):

        print("Patient ID:", self.pid)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)
        print("Disease:", self.disease)


    def add_medicine(self):

        name=input("Enter the medicine name:")
        dosage = input("Enter dosage: ")
        time = input("Enter medicine time: ")
        frequency=input("Enter frequency: ")

        medicine = Medicine_Scheduling(name, dosage, time, frequency)
        self.medicines.append(medicine)

class Medicine_Scheduling():
    def __init__(self,name,dosage,time,frequency):
       
        self.name=name
        self.dosage=dosage
        self.time=time
        self.frequency=frequency

class NursingManagementSystem:
    def __init__(self):
        self.patients = []

    def add_patient(self):
    
        try:
            pid = int(input("Enter patient ID: "))

            for patient in self.patients:
                if patient.pid==pid:
                    print("Patient ID already exists!")
                    return
        except ValueError:
            print("Please enter a valid number for ID and age.")

        name=input("Enter patient name:")
        age=int(input("Enter patient age:"))
        gender=input("Enter patient gender:")        
        disease=input("Enter patient disease:")
    
        new_patient=Patient(name,age,gender,disease,pid)
        self.patients.append(new_patient)
    
        print("Patient added successfully!")

    def search_patient(self):
    
            pid=int(input("Enter patient ID to search:"))
            for patient in self.patients:
                if patient.pid==pid:
                    patient.view_patient_details()
                    return
            else:
                print("Patient not found.")

    def assign_medicine(self):
        pid = int(input("Enter patient ID: "))
        for patient in self.patients:
            if patient.pid == pid:
                patient.add_medicine()
                print("Medicine assigned successfully!")
                return

        print("Patient not found.")


    def delete_patient(self):
            pid = int(input("Enter patient ID: "))
            for patient in self.patients:
                if patient.pid == pid:
                    self.patients.remove(patient)
                    print("Patient deleted successfully!")           
                    return
                else:
                    print("Patient not found")

main()




    

    




        

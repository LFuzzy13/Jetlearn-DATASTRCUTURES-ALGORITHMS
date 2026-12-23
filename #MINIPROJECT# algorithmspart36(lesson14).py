class Patient:
    def __init__(self,patient_id,name,age,problem,priority = "Normal"):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.problem = problem
        self.priority = priority

    def display(self):
        print(
            "| ID:",
            self.patient_id,
            "| Name:",
            self.name,
            "| Age:",
            self.age,
            "| Problem:",
            self.problem,
            "| Priority:",
            self.priority,
       )

    def file_format(self):
        return (
            f"{self.patient_id},{self.name},{self.age},{self.problem},{self.priority}"
        )

class Queue:
    def __init__(self):
        self.items=[]
    def enqueue(self,patient):
        self.items.append(patient)
    def dequeue(self):
        if self.items:
            return self.items.pop(0)
        return None

    def display(self):
        if not self.items:
            print("\n Normal queue is empty")
            return


        print("\nNormal Patients:")
        for i, patient in enumerate(self.items[:20],1):
            print(i,".",patient.name,"- ID:", patient.patient_id)


class PriorityQueue:
    priorities = {"Critical": 1, "High": 2, "Medium": 3}

    def __init__ (self):
        self.items = []

    def add(self,patient):
        self.items.append(patient)
        self.items.sort(key=lambda p: self.priorities[p.priority])

    def display(self):
        if not self.items:
            print("\nEmergency queue is empty.")
            return
        print ("\nEmergency Patients:")
        for i, patient in enumerate(self.items[:20],1):
            print(
                i,".",patient.name,"- ID:",patient.patient_id, "-",patient.priority            
            )

class TreeNode:
    def __init__(self,name):
        self.name = name
        self.children = []

class HospitalTree:
    def __init__(self):
        self.root=TreeNode("Hospital")

        departments = {
        "Emergency":["Trauma Unit", "ICU"],
        "Cardiology":["ECG Room","Cardiac Ward"],
        "Neurology": ["MRI Room", "CT Scans"],
        "Orthopedics": ["X-RAY Room", "Fracture Ward"],
        "Pharmacy" : ["Medicine Counter"],
        }

        for department,rooms in departments.items():
            node = TreeNode(department)
            for room in rooms:
                node.children.append(TreeNode(room))
            self.root.children.append(node)

    def display_recursive(self,node,level=0):
        print("  " * level + "|--", node.name)
        for child in node.children:
            self.display_recursive(child,level+1)

    def display(self):
        print("\n+======-+* HOSPITAL DEPARTMENTS *+-======+")
        self.display_recursive(self.root)

class HospitalGraph:
    def __init__(self):
        self.graph = {
            "Entrance": ["Reception", "Emergency"],
            "Reception": ["Entrance", "Waiting Area", "Pharmacy"],
            "Emergency": ["Entrance", "ICU", "Laboratory"],
            "Waiting Area": ["Reception", "Cardiology", "Neurology"],
            "Cardiology": ["Waiting Area", "Pharmacy"],
            "Neurology": ["Waiting Area", "MRI Room"],
            "ICU": ["Emergency", "Cardiology"],
            "Laboratory": ["Emergency", "Pharmacy"],
            "Pharmacy": ["Reception", "Cardiology", "Laboratory"],
            "MRI Room": ["Neurology"],
        }
    def display(self):
        print("\n -===-+* HOSPITAL MAP *+-===-")
        for place, connections in self.graph.items():
            print(place,"->",",".join(connections))
    def find_route(self,start,destination):
        if start not in self.graph or destination not in self.graph: 
            print("\nInvalid Location.")
            return
        queue = [start]
        visited = {start}
        parent = {start: None}
        while queue:
            current = queue.pop(0)
            if current == destination :
                break
            for neighbour in self.graph[current]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    parent [neighbour] = current
                    queue.append (neighbour)
        if destination not in parent:
            print("\nNo route found.")
            return
        route = []
        current = destination
        while current is not None:
            route.append(current)
            current = parent[current]
        route.reverse()
        print("\n -===-+* SHORTEST ROUTE *+-===-")
        print("->".join(route))
        print("Number of stops:", len(route)-1)

class Hospital:
    def __init__(self):
        self.patients = []
        self.normal_queue = Queue()
        self.emergency_queue = PriorityQueue()
        self.department_tree = HospitalTree()
        self.hospital_graph = HospitalGraph()

    def find_patient(self,patient_id):
        for patient in self.patients:
            if patient.patient_id == patient_id:
                return patient
        return None
    def register_patient(self,emergency=False):
        print("\n+==-+*REGISTER PATIENT*+-==+")
        patient_id = int(input("Enter Patient ID: "))

        if self.find_patient(patient_id):
            print("Patient ID already exists.")
            return
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        problem = input("Enter Medical Problem: ")
        priority = "Normal"
        if emergency:
            print ("\n1. Critical")
            print("\n2. High")
            print("\n3. Medium")
            choice = input("Enter Priority: ")
            if choice =="1":
                priority = "Critical"
            elif choice == "2":
                priority = "High"
            else:
                priority = "Medium"
        patient = Patient(patient_id,name,age,problem,priority)
        self.patients.append(patient)
        if emergency:
            self.emergency_queue.add(patient)
            print("\nEmergency Patient Registered.")
        else:
            self.normal_queue.enqueue(patient)
            print("\nPatient Registered Successfully.")

    def merge_sort(self, patients):
        if len(patients) <=1:
            return patients
        mid = len(patients)//2
        left = self.merge_sort(patients[:mid])
        right = self.merge_sort(patients[:mid])

        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] .patient_id <= right[j].patient_id:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j+=1

        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def binary_search(self, patient_id):
        patients = self.merge_sort(self.patients)
        low,high=0,len(patients)-1
        while low <= high:
            mid = (low+high)//2
            current = patients[mid].patient_id
            if current == patient_id:
                return patients[mid]
            elif current < patient_id:
                low = mid +1
            else:
                high = mid +1

        return None
    def search_patient(self):
        patient_id = int(input("\nEnter Patient ID: "))
        patient = self.binary_search(patient_id)

        if patient:
            print("\nPatient Found: ")
            patient.display()
        else:
            print("Patient Not Found.")

    def sort_patients(self):
        if not self.patients:
            print("\nNo Patients Available.")
            return

        print("\n+==-+*SORTED PATIENTS*+-==+")
        for patient in self.merge_sort(self.patients):
            patient.display()

    def view_queue(self):
        print("\n+==-+*PATIENT QUEUES*+-==+")
        self.emergency_queue.display()
        self.normal_queue.display()

    def show_departments(self):
        self.department_tree.display()

    def find_route(self):
        self.hospital_graph.display()

        print ("\nAvailable Locations: ")
        for location in self.hospital_graph.graph:
            print ("-", location)

        start = input ("\n Enter Starting Location: ")
        destination = input("Enter Destination: ")

        self.hospital_graph.find_route(start,destination)

    def save_data(self):
        with open("patients.txt","w") as file:
            file.write("patient_id,name,age,problem,priority\n")
            for patient in self.patients:
                file.write(patient.file_format()+"\n")
        print ("\n Patient Records Saved To patients.txt")

    def menu (self):
        while True:

            print("\n=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=")
            print("    HOSPITAL MANAGEMENT SYSTEM")
            print("=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=")

            print("1. Register Patient")
            print("2. Register Emergency Patient")
            print("3. View Waiting Queue")
            print("4. Search Patient")
            print("5. Sort Patients")
            print("6. Hospital Departments")
            print("7. Find Hospital Route")
            print("8. Save Patient Records")
            print("9. Exit")
            choice = input("\n Enter Your Choice: ")
            if choice =="1":
                self.register_patient()
            elif choice == "2":
                self.register_patient(True)
            elif choice =="3":
                self.view_queue()
            elif choice =="4":
                self.search_patient()
            elif choice =="5":
                self.sort_patients()
            elif choice =="6":
                self.show_departments()
            elif choice =="7":
                self.find_route()
            elif choice =="8":
                self.save_data()
            elif choice == "9":
                print ("\nThank You For Using Hospital Management Systen.")
                break

            else:
                print ("\nInvalid Choice. ")

hospital = Hospital()
hospital.menu()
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
        self.items.appen(patient)
    def dequeue(self):
        if self.items:
            print("\nNormal queue is empty.")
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
        for i, patient in enumerate(self.utems[:20],1):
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
                self.root.children(node)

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
                    queue.appen (neighbour)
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


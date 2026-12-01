
# Priority Queue - Hospital Patient Management

class PriorityQueue:
    def __init__(self):
        self.queue = []

    # Add patient
    def enqueue(self, pid, name, priority):
        patient = [pid, name, priority]

        self.queue.append(patient)

        # Sort according to priority
        self.queue.sort(key=lambda x: x[2])

        print("Patient added successfully")

    # Display next patient
    def display_next(self):
        if len(self.queue) == 0:
            print("Queue is empty")
        else:
            print("Next Patient:", self.queue[0])

    # Remove treated patient
    def dequeue(self):
        if len(self.queue) == 0:
            print("Queue is empty")
        else:
            patient = self.queue.pop(0)
            print("Treated Patient:", patient)

    # Display all patients
    def display_all(self):
        if len(self.queue) == 0:
            print("No waiting patients")
        else:
            print("Waiting Patients:")
            for patient in self.queue:
                print(patient)


# Main Program
q = PriorityQueue()

q.enqueue(101, "Rahul", 2)
q.enqueue(102, "Amit", 1)
q.enqueue(103, "Priya", 3)
q.enqueue(104, "Sneha", 1)
q.enqueue(105, "Neha", 2)

print("\nAll Waiting Patients:")
q.display_all()

print("\nNext Patient to be Treated:")
q.display_next()

print("\nRemove Patient After Treatment:")
q.dequeue()

print("\nRemaining Patients:")
q.display_all()

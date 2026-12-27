class PriorityQueue:
    def __init__(self):
        self.queue = []

    def enqueue(self):
        pid = int(input("Enter Patient ID: "))
        name = input("Enter Patient Name: ")
        priority = int(input("Enter Priority (1-Critical, 2-Serious, 3-Normal): "))

        patient = (priority, pid, name)
        self.queue.append(patient)

        self.queue.sort()

        print("Patient added successfully")

    def dequeue(self):
        if len(self.queue) == 0:
            print("Queue is empty")
        else:
            patient = self.queue.pop(0)
            print("Treated Patient:", patient[2])
            print("Patient ID:", patient[1])

    def peek(self):
        if len(self.queue) == 0:
            print("Queue is empty")
        else:
            print("Next Patient:", self.queue[0][2])
            print("Priority:", self.queue[0][0])

    def display(self):
        if len(self.queue) == 0:
            print("Queue is empty")
        else:
            print("Patients in Priority Order:")
            for patient in self.queue:
                print(patient[1], patient[2], "Priority:", patient[0])


pq = PriorityQueue()

while True:
    print("\n--- Hospital Patient Management ---")
    print("1. Add Patient")
    print("2. Treat Patient")
    print("3. Display Next Patient")
    print("4. Display All Patients")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        pq.enqueue()
    elif choice == 2:
        pq.dequeue()
    elif choice == 3:
        pq.peek()
    elif choice == 4:
        pq.display()
    elif choice == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice")
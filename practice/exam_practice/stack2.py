class Stack:
    def __init__(self):
        self.stack = []

    def book_ticket(self):
        ticket_id = int(input("Enter Ticket ID: "))
        self.stack.append(ticket_id)
        print("Ticket booked successfully")

    def cancel_ticket(self):
        if len(self.stack) == 0:
            print("No tickets available")
        else:
            print("Cancelled Ticket ID:", self.stack.pop())

    def latest_ticket(self):
        if len(self.stack) == 0:
            print("No tickets available")
        else:
            print("Latest Ticket ID:", self.stack[-1])

    def display(self):
        if len(self.stack) == 0:
            print("No tickets available")
        else:
            print("Booked Tickets:", self.stack[::-1])


st = Stack()

while True:
    print("\n--- Railway Ticket Booking ---")
    print("1. Book Ticket")
    print("2. Cancel Ticket")
    print("3. Display Latest Ticket")
    print("4. Display All Tickets")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        st.book_ticket()
    elif choice == 2:
        st.cancel_ticket()
    elif choice == 3:
        st.latest_ticket()
    elif choice == 4:
        st.display()
    elif choice == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice")
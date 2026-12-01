
# Stack - Railway Reservation System

class Stack:
    def __init__(self):
        self.stack = []
        self.cancelled = None

    # Book ticket
    def push(self, ticket):
        self.stack.append(ticket)
        print("Ticket booked:", ticket)

    # Display tickets
    def display(self):
        if len(self.stack) == 0:
            print("No booked tickets")
        else:
            print("Booked Tickets:", self.stack)

    # Cancel latest ticket
    def pop(self):
        if len(self.stack) == 0:
            print("No tickets to cancel")
        else:
            self.cancelled = self.stack.pop()
            print("Ticket cancelled:", self.cancelled)

    # Display cancelled ticket
    def display_cancelled(self):
        if self.cancelled is None:
            print("No ticket cancelled")
        else:
            print("Cancelled Ticket:", self.cancelled)

    # Search ticket
    def search(self, ticket):
        if ticket in self.stack:
            print("Ticket found")
        else:
            print("Ticket not found")

    # Count tickets
    def count(self):
        print("Total booked tickets:", len(self.stack))


# Main Program
s = Stack()

s.push(101)
s.push(102)
s.push(103)
s.push(104)

print("\nAll Booked Tickets:")
s.display()

print("\nCancel Ticket:")
s.pop()

print("\nCancelled Ticket:")
s.display_cancelled()

print("\nSearch Ticket:")
s.search(102)

print("\nTotal Tickets:")
s.count()

print("\nRemaining Tickets:")
s.display()

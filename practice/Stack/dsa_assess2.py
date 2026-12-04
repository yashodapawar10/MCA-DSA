
# Transaction Management System using Stack

class Stack:
    def __init__(self):
        self.stack = []

    # 1. Push transaction
    def push(self, tid, amount):
        self.stack.append((tid, amount))
        print("Transaction added successfully")

    # 2. Pop transaction
    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print("Removed transaction:", self.stack.pop())

    # 3. Display transactions
    def display(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print("Transactions:")
            for t in reversed(self.stack):
                print("ID:", t[0], "Amount:", t[1])

    # 4. Search transaction
    def search(self, key):
        for t in self.stack:
            if t[0] == key:
                print("Transaction found:", t)
                return
        print("Transaction not found")

    # 5. Calculate sum of amounts
    def calculate_sum(self):
        total = 0

        for t in self.stack:
            total = total + t[1]

        print("Total amount:", total)

    # 6. Reverse stack using Queue
    def reverse(self):
        queue = []

        if len(self.stack) == 0:
            print("Stack is empty")
            return

        # Move stack elements to queue
        while len(self.stack) > 0:
            queue.append(self.stack.pop())

        # Move queue elements back to stack
        while len(queue) > 0:
            self.stack.append(queue.pop(0))

        print("Stack reversed successfully")


# Main program
s = Stack()

while True:
    print("\n--- TRANSACTION MANAGEMENT ---")
    print("1. Push Transaction")
    print("2. Pop Transaction")
    print("3. Display Transactions")
    print("4. Search Transaction")
    print("5. Calculate Sum")
    print("6. Reverse Stack using Queue")
    print("7. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        tid = int(input("Enter Transaction ID: "))
        amount = float(input("Enter Amount: "))
        s.push(tid, amount)

    elif ch == 2:
        s.pop()

    elif ch == 3:
        s.display()

    elif ch == 4:
        key = int(input("Enter Transaction ID to search: "))
        s.search(key)

    elif ch == 5:
        s.calculate_sum()

    elif ch == 6:
        s.reverse()

    elif ch == 7:
        print("Thank you")
        break

    else:
        print("Invalid choice")

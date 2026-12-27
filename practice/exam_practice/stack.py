class Stack:
    def __init__(self):
        self.stack = []

    def push(self):
        value = int(input("Enter element: "))
        self.stack.append(value)
        print("Element inserted")

    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print("Deleted element:", self.stack.pop())

    def peek(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print("Top element:", self.stack[-1])

    def display(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print("Stack:", self.stack[::-1])


st = Stack()

while True:
    print("\n1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        st.push()
    elif choice == 2:
        st.pop()
    elif choice == 3:
        st.peek()
    elif choice == 4:
        st.display()
    elif choice == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice")
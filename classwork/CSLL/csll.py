# Circular Singly Linked List

class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


class CSLL:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_begin(self, new_node):
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next

            new_node.next = self.head
            temp.next = new_node
            self.head = new_node

    # Insert at end
    def insert_end(self, new_node):
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next

            temp.next = new_node
            new_node.next = self.head

    # Delete from beginning
    def delete_begin(self):
        if self.head is None:
            print("List is empty")
        elif self.head.next == self.head:
            self.head = None
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next

            self.head = self.head.next
            temp.next = self.head

    # Delete from end
    def delete_end(self):
        if self.head is None:
            print("List is empty")
        elif self.head.next == self.head:
            self.head = None
        else:
            temp = self.head
            while temp.next.next != self.head:
                temp = temp.next

            temp.next = self.head

    # Display
    def display(self):
        if self.head is None:
            print("List is empty")
        else:
            temp = self.head
            while True:
                print(temp.data, end=" -> ")
                temp = temp.next
                if temp == self.head:
                    break
            print("Back to head")


# Main program
c = CSLL()

c.insert_begin(Node(20))
c.insert_begin(Node(10))
c.insert_end(Node(30))
c.insert_end(Node(40))

print("Circular Linked List:")
c.display()

c.delete_begin()
print("After deleting from beginning:")
c.display()

c.delete_end()
print("After deleting from end:")
c.display()
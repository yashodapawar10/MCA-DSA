# Singly Linked List: insertion, deletion, searching and displaying elements.

class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


class SLL:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_begin(self, new_node):
        new_node.next = self.head
        self.head = new_node

    # Insert at end
    def insert_end(self, new_node):
        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    # Delete from beginning
    def delete_begin(self):
        if self.head is None:
            print("List is empty")
        else:
            self.head = self.head.next

    # Delete from end
    def delete_end(self):
        if self.head is None:
            print("List is empty")
        elif self.head.next is None:
            self.head = None
        else:
            temp = self.head
            while temp.next.next:
                temp = temp.next
            temp.next = None

    # Search element
    def search(self, value):
        temp = self.head
        pos = 1
        while temp:
            if temp.data == value:
                print("Element found at position", pos)
                return
            temp = temp.next
            pos += 1
        print("Element not found")

    # Display
    def display(self):
        temp = self.head
        if temp is None:
            print("List is empty")
        else:
            while temp:
                print(temp.data, end=" -> ")
                temp = temp.next
            print("None")


# Main program
s = SLL()

s.insert_begin(Node(10))
s.insert_begin(Node(20))
s.insert_end(Node(30))

print("Linked List:")
s.display()

s.search(10)

s.delete_begin()
print("After deleting from beginning:")
s.display()

s.delete_end()
print("After deleting from end:")
s.display()
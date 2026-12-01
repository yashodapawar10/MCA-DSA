
# Singly Linked List - Product Management

class Node:
    def __init__(self, pid, name, qty, price):
        self.pid = pid
        self.name = name
        self.qty = qty
        self.price = price
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Add product
    def add(self, pid, name, qty, price):
        new_node = Node(pid, name, qty, price)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

        print("Product added successfully")

    # Search product
    def search(self, pid):
        temp = self.head

        while temp:
            if temp.pid == pid:
                print("Product Found:", temp.name)
                print("Quantity:", temp.qty)
                print("Price:", temp.price)
                return temp
            temp = temp.next

        print("Product not found")
        return None

    # Update quantity
    def update(self, pid, qty):
        temp = self.search(pid)

        if temp:
            temp.qty = qty
            print("Quantity updated")

    # Delete product
    def delete(self, pid):
        temp = self.head

        if temp and temp.pid == pid:
            self.head = temp.next
            print("Product deleted")
            return

        while temp and temp.next:
            if temp.next.pid == pid:
                temp.next = temp.next.next
                print("Product deleted")
                return
            temp = temp.next

        print("Product not found")

    # Display all products
    def display(self):
        temp = self.head

        if temp is None:
            print("List is empty")
            return

        while temp:
            print(temp.pid, temp.name, temp.qty, temp.price)
            temp = temp.next

    # Highest price product
    def highest_price(self):
        temp = self.head

        if temp is None:
            print("List is empty")
            return

        highest = temp

        while temp:
            if temp.price > highest.price:
                highest = temp
            temp = temp.next

        print("Highest Price Product:", highest.name)
        print("Price:", highest.price)

    # Products below quantity limit
    def low_quantity(self, limit):
        temp = self.head

        while temp:
            if temp.qty < limit:
                print(temp.pid, temp.name, temp.qty)
            temp = temp.next


# Main Program
l = LinkedList()

l.add(101, "Rice", 10, 60)
l.add(102, "Sugar", 5, 45)
l.add(103, "Oil", 20, 150)
l.add(104, "Wheat", 3, 50)

print("\nAll Products:")
l.display()

print("\nSearch Product:")
l.search(102)

print("\nUpdate Quantity:")
l.update(102, 15)

print("\nDelete Product:")
l.delete(104)

print("\nHighest Price:")
l.highest_price()

print("\nProducts Below Quantity 10:")
l.low_quantity(10)

print("\nFinal Product List:")
l.display()

# BST using Linked List

class Node:
    def __init__(self, value):
        self.left = None
        self.data = value
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.count = 0

    def insert(self, new_node):
        if self.root is None:
            self.root = new_node
            self.count += 1
        else:
            temp = self.root
            while True:
                if new_node.data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        self.count += 1
                        return
                    else:
                        temp = temp.left

                else:
                    if temp.right is None:
                        temp.right = new_node
                        self.count += 1
                        return
                    else:
                        temp = temp.right

    # Display in ascending order
    def inorder(self, rt):
        if rt is None:
            return
        self.inorder(rt.left)
        print(rt.data, end=" ")
        self.inorder(rt.right)

    # Find lowest score
    def findmin(self):
        temp = self.root
        while temp.left:
            temp = temp.left
        return temp.data

    # Find highest score
    def findmax(self):
        temp = self.root
        while temp.right:
            temp = temp.right
        return temp.data

    # Count scores above 50
    def countabove50(self, rt):
        if rt is None:
            return 0

        count = 1 if rt.data > 50 else 0

        return (count + self.countabove50(rt.left)
                + self.countabove50(rt.right))

    # Search a score
    def search(self, rt, key):
        if rt is None:
            return False

        if rt.data == key:
            return True
        elif key < rt.data:
            return self.search(rt.left, key)
        else:
            return self.search(rt.right, key)

    # Calculate total
    def total(self, rt):
        if rt is None:
            return 0

        return (rt.data + self.total(rt.left)
                + self.total(rt.right))

    # Calculate average
    def average(self):
        return self.total(self.root) / self.count


# Create BST
b1 = BST()

# Insert scores
b1.insert(Node(45))
b1.insert(Node(78))
b1.insert(Node(32))
b1.insert(Node(89))
b1.insert(Node(56))
b1.insert(Node(92))
b1.insert(Node(67))
b1.insert(Node(34))
b1.insert(Node(85))
b1.insert(Node(73))
b1.insert(Node(61))
b1.insert(Node(98))

# Display scores
print("Scores in ascending order:")
b1.inorder(b1.root)
print()

# Find lowest and highest
print("Lowest score:", b1.findmin())
print("Highest score:", b1.findmax())

# Count above 50
print("Students scoring above 50:",
      b1.countabove50(b1.root))

# Search score
key = 78
if b1.search(b1.root, key):
    print("Score found in BST")
else:
    print("Score not found in BST")

# Find average
print("Average score:", round(b1.average(), 2))
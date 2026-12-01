
# BST - Examination Result Management

class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert node
    def insert(self, value):
        new_node = Node(value)

        if self.root is None:
            self.root = new_node
        else:
            temp = self.root

            while True:
                if value < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        break
                    else:
                        temp = temp.left

                else:
                    if temp.right is None:
                        temp.right = new_node
                        break
                    else:
                        temp = temp.right

    # Inorder - Ascending order
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # Find lowest score
    def lowest(self):
        temp = self.root

        if temp is None:
            print("BST is empty")
            return

        while temp.left:
            temp = temp.left

        print("Lowest Score:", temp.data)

    # Find highest score
    def highest(self):
        temp = self.root

        if temp is None:
            print("BST is empty")
            return

        while temp.right:
            temp = temp.right

        print("Highest Score:", temp.data)

    # Count scores above 50
    def count_above_50(self, root):
        if root is None:
            return 0

        count = 0

        if root.data > 50:
            count = 1

        return (count +
                self.count_above_50(root.left) +
                self.count_above_50(root.right))

    # Search score
    def search(self, value):
        temp = self.root

        while temp:
            if temp.data == value:
                print("Score found")
                return

            elif value < temp.data:
                temp = temp.left

            else:
                temp = temp.right

        print("Score not found")

    # Find minimum node
    def min_value(self, root):
        temp = root

        while temp.left:
            temp = temp.left

        return temp.data

    # Delete node
    def delete(self, root, value):
        if root is None:
            return root

        if value < root.data:
            root.left = self.delete(root.left, value)

        elif value > root.data:
            root.right = self.delete(root.right, value)

        else:
            # No left child
            if root.left is None:
                return root.right

            # No right child
            elif root.right is None:
                return root.left

            # Two children
            root.data = self.min_value(root.right)
            root.right = self.delete(root.right, root.data)

        return root

    # Calculate total and count
    def calculate(self, root):
        if root is None:
            return 0, 0

        left_sum, left_count = self.calculate(root.left)
        right_sum, right_count = self.calculate(root.right)

        total = root.data + left_sum + right_sum
        count = 1 + left_count + right_count

        return total, count


# Main Program
b = BST()

scores = [45, 78, 32, 89, 56, 92,
          67, 34, 85, 73, 61, 98]

for score in scores:
    b.insert(score)

print("Scores in Ascending Order:")
b.inorder(b.root)

print("\n")
b.lowest()
b.highest()

print("Students scoring above 50:",
      b.count_above_50(b.root))

print("\nSearch Score:")
b.search(67)

print("\nDelete Score 67:")
b.root = b.delete(b.root, 67)

print("Scores After Deletion:")
b.inorder(b.root)

total, count = b.calculate(b.root)

print("\nAverage Score:", total / count)

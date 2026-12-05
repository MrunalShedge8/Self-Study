class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None
        self.cnt = 0  # Separate variable name from the count() method

    def insert(self, new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root
            while True:
                if new_node.data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        return
                    else:
                        temp = temp.left
                else:
                    if temp.right is None:
                        temp.right = new_node
                        return
                    else:
                        temp = temp.right

    def inorder(self, rt):
        if rt is None:
            return
        self.inorder(rt.left)
        print(rt.data, end=" ")
        self.inorder(rt.right)

    def preorder(self, rt):
        if rt is None:
            return
        print(rt.data, end=" ")
        self.preorder(rt.left)
        self.preorder(rt.right)

    def count(self, rt):
        if rt is None:
            return
        self.count(rt.left)
        self.cnt += 1
        self.count(rt.right)

    def search(self, target):
        temp = self.root
        while temp:  # Loop down the tree
            if temp.data == target:
                return True
            elif target < temp.data:  # Go left if target is smaller
                temp = temp.left
            else:
                temp = temp.right
        return False

    def findMinMax(self, rt):
        temp = rt
        while temp.left:
            temp = temp.left
        print("Min value:", temp.data)

        temp = rt
        while temp.right:
            temp = temp.right
        print("Max value is:", temp.data)


b = BST()
b.insert(Node(45))
b.insert(Node(35))
b.insert(Node(40))
b.insert(Node(49))
b.insert(Node(50))
b.insert(Node(400))
b.insert(Node(490))

print("Inorder:")
b.inorder(b.root)

print("\nPreorder:")
b.preorder(b.root)

b.count(b.root.left)
print("\nCount (left subtree):", b.cnt)

print("Search 45:", b.search(45))
b.findMinMax(b.root)
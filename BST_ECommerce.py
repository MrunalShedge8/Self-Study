class Node:
    def __init__(self, value):
        self.left = None
        self.data = value
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, val):
        new_node = Node(val)
        if self.root is None:
            self.root = new_node
            return

        temp = self.root
        while True:
            if val < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return
                temp = temp.right

    def search(self, key):
        temp = self.root
        while temp:
            if temp.data == key:
                return True
            temp = temp.left if key < temp.data else temp.right
        return False

    def inorder(self, rt):
        if rt is None:
            return
        self.inorder(rt.left)
        print(rt.data, end=" ")
        self.inorder(rt.right)

    def find_min_max(self):
        if self.root is None:
            return None, None

        lo = self.root
        while lo.left:
            lo = lo.left

        hi = self.root
        while hi.right:
            hi = hi.right

        return lo.data, hi.data

    def count_under(self, rt, limit):
        if rt is None:
            return 0
        if rt.data < limit:
            return 1 + self.count_under(rt.left, limit) + self.count_under(rt.right, limit)
        return self.count_under(rt.left, limit)

    def del_node(self, rt, val):
        if rt is None:
            return None
        if val < rt.data:
            rt.left = self.del_node(rt.left, val)
        elif val > rt.data:
            rt.right = self.del_node(rt.right, val)
        else:
            if rt.left is None:
                return rt.right
            if rt.right is None:
                return rt.left
            succ = rt.right
            while succ.left:
                succ = succ.left
            rt.data = succ.data
            rt.right = self.del_node(rt.right, succ.data)
        return rt


store = BST()
for price in [1200, 450, 2500, 300, 800, 1800, 3200]:
    store.insert(price)

print("Sorted prices:", end=" ")
store.inorder(store.root)

print("\nPrice 800 available?", store.search(800))

cheapest, costliest = store.find_min_max()
print("Cheapest:", cheapest, "| Most expensive:", costliest)

print("Products under 1000:", store.count_under(store.root, 1000))

store.root = store.del_node(store.root, 2500)  # remove discontinued price
print("After removing 2500:", end=" ")
store.inorder(store.root)
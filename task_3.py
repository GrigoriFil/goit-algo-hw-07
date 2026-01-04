class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root

def find_sum(root):
    if root is None:
        return 0
    
    return root.val + find_sum(root.left) + find_sum(root.right)

if __name__ == "__main__":
    root = Node(20)
    root = insert(root, 10)
    root = insert(root, 30)
    root = insert(root, 5)
    root = insert(root, 15)

    print(f"Сума всіх значень: {find_sum(root)}")
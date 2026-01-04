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

def find_max(root):
    if root is None:
        return None
    
    current = root
    while current.right is not None:
        current = current.right
    return current.val

if __name__ == "__main__":
    root = Node(20)
    root = insert(root, 10)
    root = insert(root, 30)
    root = insert(root, 40)
    
    print(f"Максимальне значення: {find_max(root)}")
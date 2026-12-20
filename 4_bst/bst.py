# bst.py
# İkili axtarış ağacı (BST). Mövzu 13: {8,12,6,9,15,30,10,4,20} ardıcıllığı.

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, value):
        """Əlavə et. Orta O(log n), ən pis (balanssız) O(n)."""
        if self.root is None:
            self.root = Node(value)
            return
        cur = self.root
        while True:
            if value < cur.value:                 # BST invariantı: sol < kök
                if cur.left is None:
                    cur.left = Node(value)
                    return
                cur = cur.left
            else:                                 # sağ >= kök
                if cur.right is None:
                    cur.right = Node(value)
                    return
                cur = cur.right

    def search(self, value):
        cur = self.root
        while cur is not None:
            if value == cur.value:
                return True
            cur = cur.left if value < cur.value else cur.right
        return False

    def minimum(self):
        cur = self.root
        while cur.left is not None:
            cur = cur.left
        return cur.value

    def maximum(self):
        cur = self.root
        while cur.right is not None:
            cur = cur.right
        return cur.value

    def height(self, node="root"):
        """Hündürlük = ən uzun yoldakı KƏNAR sayı. Boş ağac: -1."""
        if node == "root":
            node = self.root
        if node is None:
            return -1
        return 1 + max(self.height(node.left), self.height(node.right))

    def preorder(self, node="root"):
        if node == "root":
            node = self.root
        return [] if node is None else [node.value] + self.preorder(node.left) + self.preorder(node.right)

    def inorder(self, node="root"):
        if node == "root":
            node = self.root
        return [] if node is None else self.inorder(node.left) + [node.value] + self.inorder(node.right)

    def postorder(self, node="root"):
        if node == "root":
            node = self.root
        return [] if node is None else self.postorder(node.left) + self.postorder(node.right) + [node.value]


if __name__ == "__main__":
    tree = BST()
    for v in [8, 12, 6, 9, 15, 30, 10, 4, 20]:
        tree.insert(v)
    print("Minimum  :", tree.minimum())
    print("Maksimum :", tree.maximum())
    print("Hündürlük:", tree.height())
    print("Preorder :", tree.preorder())
    print("Inorder  :", tree.inorder())
    print("Postorder:", tree.postorder())
    print("10 var?  :", tree.search(10), "| 99 var?:", tree.search(99))
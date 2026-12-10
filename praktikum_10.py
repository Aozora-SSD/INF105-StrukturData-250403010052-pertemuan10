class BSTNode:
    """Representasi satu simpul pada Binary Search Tree di memori Heap."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BinarySearchTree:
    """Implementasi Binary Search Tree (BST) Kustom dari Nol."""
    def __init__(self):
        self.root = None
    
    def insert(self, key):
        """Antarmuka publik untuk menyisipkan kunci baru ke BST."""
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        return node
    
    def search(self, key):
        """Mencari apakah kunci ada di dalam BST. Mengembalikan True/False."""
        return self._search_recursive(self.root, key)
        
    def _search_recursive(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def inorder_traversal(self):
        """Mengembalikan daftar kunci terurut ascending (L-N-R)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)
#code2
    def find_min_node(self, node):
        """Mencari simpul dengan nilai kunci terkecil pada suatu subtree."""
        current = node
        while current is not None and current.left is not None:
            current = current.left
        return current

    def delete(self, key):
        """Antarmuka publik untuk menghapus simpul berdasarkan kunci."""
        self.root = self._delete_recursive(self.root, key)
    
    def _delete_recursive(self, node, key):
        if node is None:
            return None
        # 1. Telusuri posisi simpul yang akan dihapus
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
        # Simpul ditemukan! Tangani 3 kasus penghapusan:
        # Kasus 1 (0 anak) & Kasus 2 (1 anak kanan)
            if node.left is None:
                return node.right
        # Kasus 2 (1 anak kiri)
            elif node.right is None:
                return node.left
        #Kasus 3 (2 anak): Cari In-Order Successor di subtree kanan
            successor = self.find_min_node(node.right)
            node.key = successor.key
            node.right = self._delete_recursive(node.right, successor.key)
            return node

if __name__ == "__main__":
    print("=== TUGAS 1: insert, search, inorder ===")

    bst = BinarySearchTree()
    data = [50, 30, 70, 20, 40, 60, 80]
    for val in data:
        bst.insert(val)

    print("Urutan masukan  :", data)
    print("In-order        :", bst.inorder_traversal())
    print("search(40)      :", bst.search(40))
    print("search(99)      :", bst.search(99)) 

    print("\n=== TUGAS 2: delete 3 kasus ===")

    bst.delete(20)      # Kasus 1: leaf node (0 anak)
    print("Hapus 20 (0 anak):", bst.inorder_traversal())

    bst.delete(30)      # Kasus 2: 1 anak (anak 40)
    print("Hapus 30 (1 anak):", bst.inorder_traversal())

    bst.delete(50)      # Kasus 3: 2 anak (root utama)
    print("Hapus 50 (2 anak):", bst.inorder_traversal())


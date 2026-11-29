from collections import deque

keys = [45, 25, 65, 15, 35, 55, 75, 60]

class BSTNode():
    def __init__(self,value,parent = None):
        self.value = value
        self.parent = parent
        self.left = None
        self.right = None

class BST():
    def __init__(self, root = None):
        self.root = BSTNode(root) if root is not None else None

    def add(self, value):
        if self.root is None:
            self.root = BSTNode(value)
            return

        cur_node = self.root
        while True:
            if value< cur_node.value:
                if cur_node.left is None:
                    cur_node.left = BSTNode(value, parent = cur_node)
                    break
                cur_node = cur_node.left

            if value> cur_node.value:
                if cur_node.right is None:
                    cur_node.right = BSTNode(value, parent = cur_node)
                    break
                cur_node = cur_node.right

            else: break

    def __repr__(self):
        if self.root is None: return "Пустое дерево"

        lines = []
        queue = deque([self.root])

        while queue:
            node = queue.popleft()
            children = []

            if node.left:
                children.append(str(node.left.value))
                queue.append(node.left)

            if node.right:
                children.append(str(node.right.value))
                queue.append(node.right)

            lines.append(f"{node.value}: {", ".join(children)}")
        return "\n".join(lines)

    def find(self,target):
        cur_node = self.root
        while cur_node is not None:
            if target == cur_node.value:
                return True 
            elif target < cur_node.value:
                cur_node = cur_node.left
            else:
                cur_node = cur_node.right
        return False

    def height(self, node=None):
        if node is None:
            if self.root is None:
                return -1  
            node = self.root

        def _height(curr):
            if curr is None:
                return -1 
            return max(_height(curr.left), _height(curr.right)) + 1

        return _height(node)


def main():
    tree = BST()
    for k in keys: tree.add(k)
    print(tree,'\n')
    print(tree.find(60),tree.find(58), '\n')
    print(tree.height(), '\n')

    tree1 = BST()
    for k in sorted(keys):tree1.add(k)
    print(tree1.height(),'\n')
    print(tree1)


if __name__ == '__main__':
    main()
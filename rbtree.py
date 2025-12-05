# Red-Black Tree 구현
from enum import Enum


class Color(Enum):
    RED = 1
    BLACK = 2


class Node:
    """RB Tree의 노드"""

    def __init__(self, key: int | None):
        self.key: int | None = key
        self.color: Color = Color.BLACK
        self.left: Node | None = None
        self.right: Node | None = None
        self.parent: Node | None = None


class RBTree:
    """Red-Black Tree"""

    def __init__(self):
        self.NIL = Node(None)
        self.NIL.color = Color.BLACK
        self.root = self.NIL

    def left_rotate(self, x: Node):
        if x.right is self.NIL:
            return

        y = x.right

        y.parent = x.parent
        if x.parent.left is x:
            x.parent.left = y
        elif x.parent.right is x:
            x.parent.right = y
        x.parent = y

        x.right = y.left
        if y.left is not self.NIL:
            y.left.parent = x
        y.left = x

        if x is self.root:
            self.root = y

    def right_rotate(self, x: Node):
        if x.left is self.NIL:
            return

        y = x.left

        y.parent = x.parent
        if x.parent.left is x:
            x.parent.left = y
        elif x.parent.right is x:
            x.parent.right = y
        x.parent = y

        x.left = y.right
        if y.right is not self.NIL:
            y.right.parent = x
        y.right = x

        if x is self.root:
            self.root = y

    def insert(self, key: int):
        new = Node(key)
        new.color = Color.RED
        new.left = self.NIL
        new.right = self.NIL
        new.parent = self.NIL

        if self.root is self.NIL:
            self.root = new
            self.insert_fixup(new)
            return

        parent = self.NIL
        current = self.root
        while current is not self.NIL:
            parent = current
            if key < current.key:
                current = current.left
            elif key > current.key:
                current = current.right
            else:
                return

        new.parent = parent
        if key < parent.key:
            parent.left = new
        else:
            parent.right = new

        self.insert_fixup(new)

    def insert_fixup(self, z: Node):
        if z is self.root:
            z.color = Color.BLACK
            return

        if z.parent.color == Color.BLACK:
            return

        parent = z.parent
        grand = parent.parent
        uncle = grand.left if grand.right is parent else grand.right
        if uncle.color == Color.RED:
            uncle.color = Color.BLACK
            parent.color = Color.BLACK
            grand.color = Color.RED
            self.insert_fixup(grand)
        else:
            if grand.right is parent and parent.right is z:
                parent.color = Color.BLACK
                grand.color = Color.RED
                self.left_rotate(grand)
            elif grand.left is parent and parent.left is z:
                parent.color = Color.BLACK
                grand.color = Color.RED
                self.right_rotate(grand)
            elif grand.right is parent and parent.left is z:
                self.right_rotate(parent)
                self.insert_fixup(parent)
            elif grand.left is parent and parent.right is z:
                self.left_rotate(parent)
                self.insert_fixup(parent)

    def search(self, key: int) -> Node | None:
        current = self.root
        while current is not self.NIL:
            if key < current.key:
                current = current.left
            elif key > current.key:
                current = current.right
            else:
                return current

        return None

    def inorder(self) -> list[int]:
        results = []
        stack = []

        current: Node = self.root
        while stack or current is not self.NIL:
            while current is not self.NIL:
                stack.append(current)
                current = current.left

            current = stack.pop()
            results.append(current.key)
            current = current.right

        return results

    def minimum(self, node: Node) -> Node:
        current = node
        while current.left is not self.NIL:
            current = current.left
        return current

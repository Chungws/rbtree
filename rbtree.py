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

    def transplant(self, u: Node, v: Node):
        if u.parent is self.NIL:
            self.root = v
            return

        if u.parent.left is u:
            u.parent.left = v
        elif u.parent.right is u:
            u.parent.right = v
        v.parent = u.parent

    def delete(self, key: int):
        z = self.search(key)
        if z is None:
            return

        if z.left is self.NIL and z.right is self.NIL:
            if z is self.root:
                self.root = self.NIL
                return

            if z.parent.left is z:
                z.parent.left = self.NIL
            else:
                z.parent.right = self.NIL

            if z.color == Color.BLACK:
                self.NIL.parent = z.parent
                self.delete_fixup(self.NIL)
                self.NIL.parent = None
        elif z.left is not self.NIL and z.right is not self.NIL:
            y = self.minimum(z.right)
            y_orig_color = y.color
            x = y.right

            if y.parent is not z:
                self.transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            else:
                x.parent = y

            self.transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color

            if y_orig_color == Color.BLACK:
                self.delete_fixup(x)
        else:
            child = z.left if z.left is not self.NIL else z.right
            self.transplant(z, child)
            if z.color == Color.BLACK:
                self.delete_fixup(child)

    def delete_fixup(self, x: Node):
        if x.color == Color.RED:
            x.color = Color.BLACK
            return

        if x is self.root:
            return

        parent = x.parent
        sibling = parent.left if parent.right is x else parent.right

        if sibling.color == Color.RED:
            sibling.color = Color.BLACK
            parent.color = Color.RED
            if parent.right is x:
                self.right_rotate(parent)
            else:
                self.left_rotate(parent)
            self.delete_fixup(x)
            return

        if sibling.left.color == Color.BLACK and sibling.right.color == Color.BLACK:
            sibling.color = Color.RED
            if parent.color == Color.RED:
                parent.color = Color.BLACK
                return
            if parent is self.root:
                return
            self.delete_fixup(parent)
            return

        if (
            parent.left is x
            and sibling.left.color == Color.RED
            and sibling.right.color == Color.BLACK
        ):
            sibling.color, sibling.left.color = sibling.left.color, sibling.color
            self.right_rotate(sibling)
            self.delete_fixup(x)
        elif (
            parent.right is x
            and sibling.right.color == Color.RED
            and sibling.left.color == Color.BLACK
        ):
            sibling.color, sibling.right.color = sibling.right.color, sibling.color
            self.left_rotate(sibling)
            self.delete_fixup(x)
        elif parent.left is x and sibling.right.color == Color.RED:
            sibling.color = parent.color
            parent.color = Color.BLACK
            sibling.right.color = Color.BLACK
            self.left_rotate(parent)
        elif parent.right is x and sibling.left.color == Color.RED:
            sibling.color = parent.color
            parent.color = Color.BLACK
            sibling.left.color = Color.BLACK
            self.right_rotate(parent)

    def __str__(self):
        if self.root is self.NIL:
            return "(empty)"

        lines = []
        self._build_tree_string(self.root, "", True, lines)
        return "\n".join(lines)

    def _build_tree_string(
        self,
        node: Node,
        prefix: str,
        is_last: bool,
        lines: list[str],
    ):
        color = "R" if node.color == Color.RED else "B"
        lines.append(prefix + ("└── " if is_last else "├── ") + f"{node.key}({color})")

        children = []
        if node.left is not self.NIL:
            children.append(("L", node.left))
        if node.right is not self.NIL:
            children.append(("R", node.right))

        for i, (_, child) in enumerate(children):
            is_last_child = i == len(children) - 1
            new_prefix = prefix + ("    " if is_last else "│   ")
            self._build_tree_string(child, new_prefix, is_last_child, lines)

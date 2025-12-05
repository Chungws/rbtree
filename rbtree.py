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

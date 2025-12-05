"""Phase 2 테스트: 회전 연산"""
import unittest
from rbtree import Node, Color, RBTree


class TestLeftRotate(unittest.TestCase):
    """left_rotate 테스트"""

    def test_left_rotate_basic(self):
        """기본 좌회전: x의 오른쪽 자식 y가 x의 위치로"""
        #     x(5)              y(10)
        #    /    \     →      /    \
        # NIL     y(10)      x(5)   NIL
        tree = RBTree()
        x = Node(5)
        y = Node(10)

        x.left = tree.NIL
        x.right = y
        x.parent = tree.NIL
        y.left = tree.NIL
        y.right = tree.NIL
        y.parent = x

        tree.root = x
        tree.left_rotate(x)

        self.assertIs(tree.root, y)
        self.assertIs(y.left, x)
        self.assertIs(x.parent, y)

    def test_left_rotate_with_subtree(self):
        """좌회전 시 y의 왼쪽 서브트리가 x의 오른쪽으로 이동"""
        #       x(5)                 y(10)
        #      /    \               /    \
        #   NIL     y(10)    →   x(5)    c(15)
        #           /   \        /   \
        #        b(7)  c(15)   NIL   b(7)
        tree = RBTree()
        x = Node(5)
        y = Node(10)
        b = Node(7)
        c = Node(15)

        tree.root = x
        x.parent = tree.NIL
        x.left = tree.NIL
        x.right = y

        y.parent = x
        y.left = b
        y.right = c

        b.parent = y
        b.left = tree.NIL
        b.right = tree.NIL

        c.parent = y
        c.left = tree.NIL
        c.right = tree.NIL

        tree.left_rotate(x)

        self.assertIs(tree.root, y)
        self.assertIs(y.left, x)
        self.assertIs(x.right, b)
        self.assertIs(b.parent, x)

    def test_left_rotate_non_root(self):
        """루트가 아닌 노드의 좌회전"""
        #         p(20)                  p(20)
        #        /                      /
        #      x(5)           →       y(10)
        #     /    \                  /    \
        #   NIL    y(10)            x(5)   NIL
        tree = RBTree()
        p = Node(20)
        x = Node(5)
        y = Node(10)

        tree.root = p
        p.parent = tree.NIL
        p.left = x
        p.right = tree.NIL

        x.parent = p
        x.left = tree.NIL
        x.right = y

        y.parent = x
        y.left = tree.NIL
        y.right = tree.NIL

        tree.left_rotate(x)

        self.assertIs(tree.root, p)
        self.assertIs(p.left, y)
        self.assertIs(y.parent, p)
        self.assertIs(y.left, x)
        self.assertIs(x.parent, y)


class TestRightRotate(unittest.TestCase):
    """right_rotate 테스트"""

    def test_right_rotate_basic(self):
        """기본 우회전: x의 왼쪽 자식 y가 x의 위치로"""
        #       x(10)           y(5)
        #       /    \    →    /    \
        #    y(5)   NIL      NIL   x(10)
        tree = RBTree()
        x = Node(10)
        y = Node(5)

        x.left = y
        x.right = tree.NIL
        x.parent = tree.NIL
        y.left = tree.NIL
        y.right = tree.NIL
        y.parent = x

        tree.root = x
        tree.right_rotate(x)

        self.assertIs(tree.root, y)
        self.assertIs(y.right, x)
        self.assertIs(x.parent, y)

    def test_right_rotate_with_subtree(self):
        """우회전 시 y의 오른쪽 서브트리가 x의 왼쪽으로 이동"""
        #         x(10)              y(5)
        #        /     \            /    \
        #      y(5)   NIL    →   a(3)   x(10)
        #      /  \                     /    \
        #   a(3)  b(7)               b(7)   NIL
        tree = RBTree()
        x = Node(10)
        y = Node(5)
        a = Node(3)
        b = Node(7)

        tree.root = x
        x.parent = tree.NIL
        x.left = y
        x.right = tree.NIL

        y.parent = x
        y.left = a
        y.right = b

        a.parent = y
        a.left = tree.NIL
        a.right = tree.NIL

        b.parent = y
        b.left = tree.NIL
        b.right = tree.NIL

        tree.right_rotate(x)

        self.assertIs(tree.root, y)
        self.assertIs(y.right, x)
        self.assertIs(x.left, b)
        self.assertIs(b.parent, x)

    def test_right_rotate_non_root(self):
        """루트가 아닌 노드의 우회전"""
        #       p(20)                p(20)
        #           \                    \
        #          x(10)       →        y(5)
        #          /   \                /   \
        #       y(5)   NIL            NIL  x(10)
        tree = RBTree()
        p = Node(20)
        x = Node(10)
        y = Node(5)

        tree.root = p
        p.parent = tree.NIL
        p.left = tree.NIL
        p.right = x

        x.parent = p
        x.left = y
        x.right = tree.NIL

        y.parent = x
        y.left = tree.NIL
        y.right = tree.NIL

        tree.right_rotate(x)

        self.assertIs(tree.root, p)
        self.assertIs(p.right, y)
        self.assertIs(y.parent, p)
        self.assertIs(y.right, x)
        self.assertIs(x.parent, y)


if __name__ == '__main__':
    unittest.main()

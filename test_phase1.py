"""Phase 1 테스트: 기본 구조"""
import unittest
from rbtree import Node, Color, RBTree


class TestNode(unittest.TestCase):
    """Node 클래스 테스트"""

    def test_node_has_key(self):
        """노드가 key를 저장하는지"""
        node = Node(10)
        self.assertEqual(node.key, 10)

    def test_node_has_color(self):
        """노드가 color 속성을 가지는지"""
        node = Node(10)
        self.assertIn(node.color, [Color.RED, Color.BLACK])

    def test_node_has_left_right_parent(self):
        """노드가 left, right, parent 속성을 가지는지"""
        node = Node(10)
        self.assertTrue(hasattr(node, 'left'))
        self.assertTrue(hasattr(node, 'right'))
        self.assertTrue(hasattr(node, 'parent'))

    def test_node_with_none_key(self):
        """NIL 노드용으로 key=None 허용"""
        node = Node(None)
        self.assertIsNone(node.key)


class TestRBTree(unittest.TestCase):
    """RBTree 클래스 테스트"""

    def test_tree_has_nil(self):
        """트리가 NIL sentinel 노드를 가지는지"""
        tree = RBTree()
        self.assertIsNotNone(tree.NIL)
        self.assertIsInstance(tree.NIL, Node)

    def test_nil_is_black(self):
        """NIL 노드가 BLACK인지"""
        tree = RBTree()
        self.assertEqual(tree.NIL.color, Color.BLACK)

    def test_nil_key_is_none(self):
        """NIL 노드의 key가 None인지"""
        tree = RBTree()
        self.assertIsNone(tree.NIL.key)

    def test_tree_has_root(self):
        """트리가 root 속성을 가지는지"""
        tree = RBTree()
        self.assertTrue(hasattr(tree, 'root'))

    def test_empty_tree_root_is_nil(self):
        """빈 트리의 root가 NIL인지"""
        tree = RBTree()
        self.assertIs(tree.root, tree.NIL)


if __name__ == '__main__':
    unittest.main()

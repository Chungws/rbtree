"""Phase 4 테스트: 탐색 & 순회"""
import unittest
from rbtree import Node, Color, RBTree


class TestSearch(unittest.TestCase):
    """search 테스트"""

    def test_search_empty_tree(self):
        """빈 트리에서 검색"""
        tree = RBTree()
        self.assertIsNone(tree.search(10))

    def test_search_single_node(self):
        """단일 노드 검색"""
        tree = RBTree()
        tree.insert(10)
        result = tree.search(10)
        self.assertIsNotNone(result)
        self.assertEqual(result.key, 10)

    def test_search_not_found(self):
        """없는 키 검색"""
        tree = RBTree()
        tree.insert(10)
        tree.insert(5)
        tree.insert(15)
        self.assertIsNone(tree.search(7))

    def test_search_left_child(self):
        """왼쪽 자식 검색"""
        tree = RBTree()
        tree.insert(10)
        tree.insert(5)
        result = tree.search(5)
        self.assertIsNotNone(result)
        self.assertEqual(result.key, 5)

    def test_search_right_child(self):
        """오른쪽 자식 검색"""
        tree = RBTree()
        tree.insert(10)
        tree.insert(15)
        result = tree.search(15)
        self.assertIsNotNone(result)
        self.assertEqual(result.key, 15)

    def test_search_deep_node(self):
        """깊은 노드 검색"""
        tree = RBTree()
        for i in [10, 5, 15, 3, 7, 12, 20]:
            tree.insert(i)
        for key in [10, 5, 15, 3, 7, 12, 20]:
            result = tree.search(key)
            self.assertIsNotNone(result)
            self.assertEqual(result.key, key)


class TestInorder(unittest.TestCase):
    """inorder 테스트"""

    def test_inorder_empty_tree(self):
        """빈 트리 순회"""
        tree = RBTree()
        self.assertEqual(tree.inorder(), [])

    def test_inorder_single_node(self):
        """단일 노드 순회"""
        tree = RBTree()
        tree.insert(10)
        self.assertEqual(tree.inorder(), [10])

    def test_inorder_three_nodes(self):
        """세 노드 순회"""
        tree = RBTree()
        tree.insert(10)
        tree.insert(5)
        tree.insert(15)
        self.assertEqual(tree.inorder(), [5, 10, 15])

    def test_inorder_ascending_insert(self):
        """오름차순 삽입 후 순회"""
        tree = RBTree()
        for i in range(1, 6):
            tree.insert(i)
        self.assertEqual(tree.inorder(), [1, 2, 3, 4, 5])

    def test_inorder_descending_insert(self):
        """내림차순 삽입 후 순회"""
        tree = RBTree()
        for i in range(5, 0, -1):
            tree.insert(i)
        self.assertEqual(tree.inorder(), [1, 2, 3, 4, 5])

    def test_inorder_random_insert(self):
        """무작위 삽입 후 순회"""
        tree = RBTree()
        for i in [5, 2, 8, 1, 3, 7, 9]:
            tree.insert(i)
        self.assertEqual(tree.inorder(), [1, 2, 3, 5, 7, 8, 9])


if __name__ == '__main__':
    unittest.main()

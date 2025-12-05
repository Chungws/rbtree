"""Phase 5 테스트: 삭제"""

import unittest
from rbtree import Color, RBTree


class TestMinimum(unittest.TestCase):
    """minimum 테스트"""

    def test_minimum_single_node(self):
        """단일 노드의 minimum"""
        tree = RBTree()
        tree.insert(10)
        self.assertEqual(tree.minimum(tree.root).key, 10)

    def test_minimum_left_chain(self):
        """왼쪽 체인에서 minimum"""
        tree = RBTree()
        for i in [10, 5, 3, 1]:
            tree.insert(i)
        self.assertEqual(tree.minimum(tree.root).key, 1)

    def test_minimum_subtree(self):
        """서브트리의 minimum"""
        tree = RBTree()
        for i in [10, 5, 15, 12, 20]:
            tree.insert(i)
        # 오른쪽 서브트리의 minimum
        right_subtree = tree.root.right
        self.assertEqual(tree.minimum(right_subtree).key, 12)


class TestTransplant(unittest.TestCase):
    """transplant 테스트"""

    def test_transplant_root(self):
        """루트 노드 transplant"""
        tree = RBTree()
        tree.insert(10)
        tree.insert(5)
        # root(10)를 left(5)로 대체
        tree.transplant(tree.root, tree.root.left)
        self.assertEqual(tree.root.key, 5)

    def test_transplant_left_child(self):
        """왼쪽 자식 transplant"""
        tree = RBTree()
        # 10, 5, 15, 3 삽입 → root=10, left=5, right=15, 5.left=3
        for i in [10, 5, 15, 3]:
            tree.insert(i)
        # 5를 3으로 대체
        node_5 = tree.root.left
        node_3 = node_5.left
        tree.transplant(node_5, node_3)
        self.assertEqual(tree.root.left.key, 3)
        self.assertIs(tree.root.left.parent, tree.root)

    def test_transplant_right_child(self):
        """오른쪽 자식 transplant"""
        tree = RBTree()
        # 10, 5, 15, 20 삽입 → root=10, left=5, right=15, 15.right=20
        for i in [10, 5, 15, 20]:
            tree.insert(i)
        # 15를 20으로 대체
        node_15 = tree.root.right
        node_20 = node_15.right
        tree.transplant(node_15, node_20)
        self.assertEqual(tree.root.right.key, 20)
        self.assertIs(tree.root.right.parent, tree.root)


class TestDeleteBasic(unittest.TestCase):
    """기본 삭제 테스트"""

    def test_delete_not_found(self):
        """없는 키 삭제"""
        tree = RBTree()
        tree.insert(10)
        tree.delete(5)  # 에러 없이 무시
        self.assertEqual(tree.inorder(), [10])

    def test_delete_single_node(self):
        """단일 노드 삭제"""
        tree = RBTree()
        tree.insert(10)
        tree.delete(10)
        self.assertEqual(tree.inorder(), [])
        self.assertIs(tree.root, tree.NIL)

    def test_delete_leaf_left(self):
        """왼쪽 리프 삭제"""
        tree = RBTree()
        tree.insert(10)
        tree.insert(5)
        tree.delete(5)
        self.assertEqual(tree.inorder(), [10])

    def test_delete_leaf_right(self):
        """오른쪽 리프 삭제"""
        tree = RBTree()
        tree.insert(10)
        tree.insert(15)
        tree.delete(15)
        self.assertEqual(tree.inorder(), [10])

    def test_delete_node_with_left_child_only(self):
        """왼쪽 자식만 있는 노드 삭제"""
        tree = RBTree()
        for i in [10, 5, 15, 3]:
            tree.insert(i)
        tree.delete(5)
        self.assertEqual(sorted(tree.inorder()), [3, 10, 15])

    def test_delete_node_with_right_child_only(self):
        """오른쪽 자식만 있는 노드 삭제"""
        tree = RBTree()
        for i in [10, 5, 15, 20]:
            tree.insert(i)
        tree.delete(15)
        self.assertEqual(sorted(tree.inorder()), [5, 10, 20])

    def test_delete_node_with_two_children(self):
        """자식 둘인 노드 삭제"""
        tree = RBTree()
        for i in [10, 5, 15, 3, 7]:
            tree.insert(i)
        tree.delete(5)
        self.assertEqual(sorted(tree.inorder()), [3, 7, 10, 15])

    def test_delete_root_with_two_children(self):
        """자식 둘인 루트 삭제"""
        tree = RBTree()
        for i in [10, 5, 15]:
            tree.insert(i)
        tree.delete(10)
        self.assertEqual(sorted(tree.inorder()), [5, 15])


class TestDeleteMultiple(unittest.TestCase):
    """다중 삭제 테스트"""

    def test_delete_all_ascending(self):
        """오름차순으로 전부 삭제"""
        tree = RBTree()
        for i in range(1, 6):
            tree.insert(i)
        for i in range(1, 6):
            tree.delete(i)
        self.assertEqual(tree.inorder(), [])

    def test_delete_all_descending(self):
        """내림차순으로 전부 삭제"""
        tree = RBTree()
        for i in range(1, 6):
            tree.insert(i)
        for i in range(5, 0, -1):
            tree.delete(i)
        self.assertEqual(tree.inorder(), [])

    def test_delete_random_order(self):
        """무작위 순서로 삭제"""
        tree = RBTree()
        for i in [5, 3, 7, 1, 4, 6, 8]:
            tree.insert(i)
        for i in [3, 7, 1, 5]:
            tree.delete(i)
        self.assertEqual(sorted(tree.inorder()), [4, 6, 8])


class TestDeleteRBProperties(unittest.TestCase):
    """삭제 후 RB 속성 유지 테스트"""

    def test_delete_maintains_rb_properties(self):
        """삭제 후 RB 속성 유지"""
        tree = RBTree()
        for i in [10, 5, 15, 3, 7, 12, 20]:
            tree.insert(i)

        tree.delete(3)
        self._check_rb_properties(tree)

        tree.delete(12)
        self._check_rb_properties(tree)

        tree.delete(10)
        self._check_rb_properties(tree)

    def test_delete_black_leaf_maintains_properties(self):
        """BLACK 리프 삭제 후 RB 속성 유지"""
        tree = RBTree()
        for i in range(1, 8):
            tree.insert(i)

        # 여러 노드 삭제하며 속성 확인
        for i in [1, 3, 5, 7]:
            tree.delete(i)
            self._check_rb_properties(tree)

    def _check_rb_properties(self, tree):
        """RB 속성 검증"""
        if tree.root is tree.NIL:
            return
        # 속성 2: 루트는 BLACK
        self.assertEqual(tree.root.color, Color.BLACK)
        # 속성 4: RED 노드의 자식은 BLACK
        self._check_no_red_red(tree, tree.root)
        # 속성 5: 모든 경로의 BLACK 수 동일
        self._check_black_height(tree, tree.root)

    def _check_no_red_red(self, tree, node):
        """RED-RED 연속 없음 확인"""
        if node is tree.NIL:
            return
        if node.color == Color.RED:
            self.assertEqual(node.left.color, Color.BLACK)
            self.assertEqual(node.right.color, Color.BLACK)
        self._check_no_red_red(tree, node.left)
        self._check_no_red_red(tree, node.right)

    def _check_black_height(self, tree, node):
        """모든 경로의 BLACK 높이가 같은지 확인"""
        if node is tree.NIL:
            return 1
        left_bh = self._check_black_height(tree, node.left)
        right_bh = self._check_black_height(tree, node.right)
        self.assertEqual(left_bh, right_bh, f"Black height mismatch at node {node.key}")
        return left_bh + (1 if node.color == Color.BLACK else 0)


if __name__ == "__main__":
    unittest.main()

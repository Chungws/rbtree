"""Phase 3 테스트: 삽입"""
import unittest
from rbtree import Node, Color, RBTree


class TestInsertBasic(unittest.TestCase):
    """기본 삽입 테스트"""

    def test_insert_single(self):
        """단일 노드 삽입"""
        tree = RBTree()
        tree.insert(10)
        self.assertEqual(tree.root.key, 10)
        self.assertEqual(tree.root.color, Color.BLACK)  # 루트는 BLACK

    def test_insert_two_nodes(self):
        """두 노드 삽입"""
        tree = RBTree()
        tree.insert(10)
        tree.insert(5)
        self.assertEqual(tree.root.key, 10)
        self.assertEqual(tree.root.left.key, 5)
        self.assertEqual(tree.root.left.color, Color.RED)

    def test_insert_two_nodes_right(self):
        """두 노드 삽입 (오른쪽)"""
        tree = RBTree()
        tree.insert(10)
        tree.insert(15)
        self.assertEqual(tree.root.key, 10)
        self.assertEqual(tree.root.right.key, 15)
        self.assertEqual(tree.root.right.color, Color.RED)

    def test_new_node_has_nil_children(self):
        """새 노드의 자식은 NIL"""
        tree = RBTree()
        tree.insert(10)
        self.assertIs(tree.root.left, tree.NIL)
        self.assertIs(tree.root.right, tree.NIL)

    def test_new_node_parent_set(self):
        """새 노드의 parent가 올바르게 설정됨"""
        tree = RBTree()
        tree.insert(10)
        tree.insert(5)
        self.assertIs(tree.root.left.parent, tree.root)


class TestInsertFixup(unittest.TestCase):
    """insert_fixup 테스트"""

    def test_case1_uncle_red(self):
        """Case 1: 삼촌이 RED - 1,2,3,4 삽입"""
        tree = RBTree()
        tree.insert(2)
        tree.insert(1)
        tree.insert(3)
        tree.insert(4)
        # 4 삽입 후 Case 1 발동
        # 결과:   2(B)
        #        /    \
        #      1(B)   3(B)
        #               \
        #               4(R)
        self.assertEqual(tree.root.key, 2)
        self.assertEqual(tree.root.color, Color.BLACK)
        self.assertEqual(tree.root.left.color, Color.BLACK)
        self.assertEqual(tree.root.right.color, Color.BLACK)
        self.assertEqual(tree.root.right.right.key, 4)
        self.assertEqual(tree.root.right.right.color, Color.RED)

    def test_case3_outside_child_left(self):
        """Case 3: 바깥쪽 자식 (왼쪽) - 3,2,1 삽입"""
        tree = RBTree()
        tree.insert(3)
        tree.insert(2)
        tree.insert(1)
        # 결과:   2(B)
        #        /    \
        #      1(R)   3(R)
        self.assertEqual(tree.root.key, 2)
        self.assertEqual(tree.root.color, Color.BLACK)
        self.assertEqual(tree.root.left.key, 1)
        self.assertEqual(tree.root.right.key, 3)

    def test_case3_outside_child_right(self):
        """Case 3: 바깥쪽 자식 (오른쪽) - 1,2,3 삽입"""
        tree = RBTree()
        tree.insert(1)
        tree.insert(2)
        tree.insert(3)
        # 결과:   2(B)
        #        /    \
        #      1(R)   3(R)
        self.assertEqual(tree.root.key, 2)
        self.assertEqual(tree.root.color, Color.BLACK)
        self.assertEqual(tree.root.left.key, 1)
        self.assertEqual(tree.root.right.key, 3)

    def test_case2_inside_child(self):
        """Case 2: 안쪽 자식 - 3,1,2 삽입"""
        tree = RBTree()
        tree.insert(3)
        tree.insert(1)
        tree.insert(2)
        # 결과:   2(B)
        #        /    \
        #      1(R)   3(R)
        self.assertEqual(tree.root.key, 2)
        self.assertEqual(tree.root.color, Color.BLACK)
        self.assertEqual(tree.root.left.key, 1)
        self.assertEqual(tree.root.right.key, 3)

    def test_case2_inside_child_right(self):
        """Case 2: 안쪽 자식 (오른쪽) - 1,3,2 삽입"""
        tree = RBTree()
        tree.insert(1)
        tree.insert(3)
        tree.insert(2)
        # 결과:   2(B)
        #        /    \
        #      1(R)   3(R)
        self.assertEqual(tree.root.key, 2)
        self.assertEqual(tree.root.color, Color.BLACK)
        self.assertEqual(tree.root.left.key, 1)
        self.assertEqual(tree.root.right.key, 3)


class TestInsertMultiple(unittest.TestCase):
    """여러 노드 삽입 테스트"""

    def test_insert_ascending(self):
        """오름차순 삽입: 1,2,3,4,5"""
        tree = RBTree()
        for i in range(1, 6):
            tree.insert(i)
        # 트리가 균형 잡혀야 함 (편향되면 안 됨)
        self.assertEqual(tree.root.color, Color.BLACK)
        # 높이가 너무 크면 안 됨
        self._check_rb_properties(tree)

    def test_insert_descending(self):
        """내림차순 삽입: 5,4,3,2,1"""
        tree = RBTree()
        for i in range(5, 0, -1):
            tree.insert(i)
        self.assertEqual(tree.root.color, Color.BLACK)
        self._check_rb_properties(tree)

    def test_insert_random_order(self):
        """무작위 순서 삽입"""
        tree = RBTree()
        for i in [5, 2, 8, 1, 3, 7, 9]:
            tree.insert(i)
        self.assertEqual(tree.root.color, Color.BLACK)
        self._check_rb_properties(tree)

    def _check_rb_properties(self, tree):
        """RB 속성 검증"""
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


if __name__ == '__main__':
    unittest.main()

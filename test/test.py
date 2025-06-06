import unittest
from src.tree import BinaryTree, is_tree_balanced


class TestBinaryTree(unittest.TestCase):
    def test_is_tree_balanced(self):
        balanced_root = BinaryTree(1, BinaryTree(2), BinaryTree(3))
        unbalanced_root = BinaryTree(1, BinaryTree(2, BinaryTree(3, BinaryTree(4))), None)
        self.assertTrue(is_tree_balanced(balanced_root))
        self.assertFalse(is_tree_balanced(unbalanced_root))

if __name__ == "__main__":
    unittest.main()
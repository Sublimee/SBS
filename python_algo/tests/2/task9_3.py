import unittest

from task9 import SimpleTree, SimpleTreeNode
from task9_2 import SimpleTreeWithBalance, SimpleTreeWithEvenSubtreeCount


class TestEvenTrees(unittest.TestCase):

    def test_1(self) -> None:
        tree = SimpleTree(None)

        self.assertEqual(tree.EvenTrees(), [])

    def test_2(self) -> None:
        root = SimpleTreeNode(1, None)
        tree = SimpleTree(root)
        tree.AddChild(root, SimpleTreeNode(2, None))
        tree.AddChild(root, SimpleTreeNode(3, None))
        tree.AddChild(root, SimpleTreeNode(4, None))

        self.assertEqual(tree.EvenTrees(), [])

    def test_3(self) -> None:
        root = SimpleTreeNode(1, None)
        child = SimpleTreeNode(2, None)
        tree = SimpleTree(root)
        tree.AddChild(root, child)
        tree.AddChild(child, SimpleTreeNode(3, None))

        self.assertEqual(tree.EvenTrees(), [])

    def test_4(self) -> None:
        root = SimpleTreeNode(1, None)
        parent = SimpleTreeNode(2, None)
        child = SimpleTreeNode(3, None)
        leaf = SimpleTreeNode(4, None)
        tree = SimpleTree(root)
        tree.AddChild(root, parent)
        tree.AddChild(parent, child)
        tree.AddChild(child, leaf)

        self.assertEqual(tree.EvenTrees(), [parent, child])
        self.assertEqual(parent.Children, [child])
        self.assertIs(child.Parent, parent)

    def test_5(self) -> None:
        root = SimpleTreeNode(1, None)
        first = SimpleTreeNode(2, None)
        second = SimpleTreeNode(2, None)
        tree = SimpleTree(root)
        tree.AddChild(root, first)
        tree.AddChild(root, second)
        tree.AddChild(root, SimpleTreeNode(3, None))
        tree.AddChild(first, SimpleTreeNode(4, None))
        tree.AddChild(second, SimpleTreeNode(5, None))

        self.assertIn(tree.EvenTrees(), [[root, first, root, second], [root, second, root, first]])

    def test_6(self) -> None:
        root = SimpleTreeNode(1, None)
        first = SimpleTreeNode(2, None)
        second = SimpleTreeNode(3, None)
        third = SimpleTreeNode(4, None)
        fourth = SimpleTreeNode(5, None)
        leaf = SimpleTreeNode(6, None)
        tree = SimpleTree(root)
        tree.AddChild(root, first)
        tree.AddChild(first, second)
        tree.AddChild(second, third)
        tree.AddChild(third, fourth)
        tree.AddChild(fourth, leaf)

        self.assertIn(tree.EvenTrees(), [[first, second, third, fourth], [third, fourth, first, second]])


class TestBalanceEvenTree(unittest.TestCase):

    def test_1(self) -> None:
        tree = SimpleTreeWithBalance(None)

        tree.BalanceEvenTree()

        self.assertIsNone(tree.Root)

    def test_2(self) -> None:
        root = SimpleTreeNode(5, None)
        child = SimpleTreeNode(7, None)
        tree = SimpleTreeWithBalance(root)
        tree.AddChild(root, child)

        tree.BalanceEvenTree()

        self.assertIs(tree.Root, child)
        self.assertIsNone(child.Parent)
        self.assertEqual(child.Children, [root])
        self.assertIs(root.Parent, child)
        self.assertEqual(root.Children, [])

    def test_3(self) -> None:
        first = SimpleTreeNode(8, None)
        second = SimpleTreeNode(2, None)
        third = SimpleTreeNode(5, None)
        fourth = SimpleTreeNode(1, None)
        tree = SimpleTreeWithBalance(first)
        tree.AddChild(first, second)
        tree.AddChild(second, third)
        tree.AddChild(third, fourth)

        tree.BalanceEvenTree()

        self.assertIs(tree.Root, third)
        self.assertIsNone(third.Parent)
        self.assertEqual(third.Children, [second, fourth])
        self.assertEqual(second.Children, [first])
        self.assertEqual(first.Children, [])
        self.assertEqual(fourth.Children, [])
        self.assertIs(first.Parent, second)
        self.assertIs(second.Parent, third)
        self.assertIs(fourth.Parent, third)
        self.assertEqual(tree.Count(), 4)

    def test_4(self) -> None:
        first = SimpleTreeNode(5, None)
        second = SimpleTreeNode(5, None)
        third = SimpleTreeNode(0, None)
        fourth = SimpleTreeNode(5, None)
        fifth = SimpleTreeNode(0, None)
        sixth = SimpleTreeNode(5, None)
        tree = SimpleTreeWithBalance(first)
        tree.AddChild(first, second)
        tree.AddChild(first, sixth)
        tree.AddChild(second, third)
        tree.AddChild(third, fourth)
        tree.AddChild(fourth, fifth)

        tree.BalanceEvenTree()

        self.assertIs(tree.Root, fourth)
        self.assertIsNone(fourth.Parent)
        self.assertEqual(fourth.Children, [second, sixth])
        self.assertEqual(second.Children, [first, third])
        self.assertEqual(sixth.Children, [fifth])
        self.assertEqual(first.Children, [])
        self.assertEqual(third.Children, [])
        self.assertEqual(fifth.Children, [])
        self.assertIs(first.Parent, second)
        self.assertIs(third.Parent, second)
        self.assertIs(fifth.Parent, sixth)
        self.assertIs(second.Parent, fourth)
        self.assertIs(sixth.Parent, fourth)
        self.assertEqual(tree.Count(), 6)


class TestCountEvenSubtrees(unittest.TestCase):

    def test_1(self) -> None:
        tree = SimpleTreeWithEvenSubtreeCount(None)

        self.assertEqual(tree.CountEvenSubtrees(None), 0)

    def test_2(self) -> None:
        root = SimpleTreeNode(1, None)
        tree = SimpleTreeWithEvenSubtreeCount(root)

        self.assertEqual(tree.CountEvenSubtrees(root), 0)

    def test_3(self) -> None:
        root = SimpleTreeNode(1, None)
        child = SimpleTreeNode(2, None)
        tree = SimpleTreeWithEvenSubtreeCount(root)
        tree.AddChild(root, child)

        self.assertEqual(tree.CountEvenSubtrees(root), 1)
        self.assertEqual(tree.CountEvenSubtrees(child), 0)

    def test_4(self) -> None:
        root = SimpleTreeNode(1, None)
        first = SimpleTreeNode(2, None)
        second = SimpleTreeNode(3, None)
        leaf = SimpleTreeNode(4, None)
        tree = SimpleTreeWithEvenSubtreeCount(root)
        tree.AddChild(root, first)
        tree.AddChild(first, second)
        tree.AddChild(second, leaf)

        self.assertEqual(tree.CountEvenSubtrees(root), 2)
        self.assertEqual(tree.CountEvenSubtrees(first), 1)
        self.assertEqual(tree.CountEvenSubtrees(second), 1)
        self.assertEqual(tree.CountEvenSubtrees(leaf), 0)

    def test_5(self) -> None:
        root = SimpleTreeNode(7, None)
        left = SimpleTreeNode(7, None)
        right = SimpleTreeNode(7, None)
        tree = SimpleTreeWithEvenSubtreeCount(root)
        tree.AddChild(root, left)
        tree.AddChild(root, right)
        tree.AddChild(left, SimpleTreeNode(7, None))
        tree.AddChild(right, SimpleTreeNode(7, None))

        self.assertEqual(tree.CountEvenSubtrees(root), 2)
        self.assertEqual(tree.CountEvenSubtrees(left), 1)
        self.assertEqual(tree.CountEvenSubtrees(right), 1)

    def test_6(self) -> None:
        root = SimpleTreeNode(1, None)
        left = SimpleTreeNode(2, None)
        right = SimpleTreeNode(3, None)
        tree = SimpleTreeWithEvenSubtreeCount(root)
        tree.AddChild(root, left)
        tree.AddChild(root, right)
        tree.AddChild(root, SimpleTreeNode(4, None))
        tree.AddChild(left, SimpleTreeNode(5, None))
        tree.AddChild(right, SimpleTreeNode(6, None))

        self.assertEqual(tree.CountEvenSubtrees(root), 3)
        self.assertEqual(tree.CountEvenSubtrees(left), 1)
        self.assertEqual(tree.CountEvenSubtrees(right), 1)

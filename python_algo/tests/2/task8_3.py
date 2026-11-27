import unittest

from task8 import Vertex, SimpleGraph
from task8_2 import DirectedGraph


class TestAddVertex(unittest.TestCase):

    def test_1(self) -> None:
        graph = SimpleGraph(3)

        graph.AddVertex(5)

        self.assertIsInstance(graph.vertex[0], Vertex)
        self.assertEqual(graph.vertex[0].Value, 5)
        self.assertIsNone(graph.vertex[1])
        self.assertIsNone(graph.vertex[2])
        self.assertEqual(graph.m_adjacency, [[0, 0, 0], [0, 0, 0], [0, 0, 0]])

    def test_2(self) -> None:
        graph = SimpleGraph(3)

        graph.AddVertex(0)
        graph.AddVertex(-5)
        graph.AddVertex(7)

        self.assertEqual(graph.vertex[0].Value, 0)
        self.assertEqual(graph.vertex[1].Value, -5)
        self.assertEqual(graph.vertex[2].Value, 7)
        self.assertEqual(graph.m_adjacency, [[0, 0, 0], [0, 0, 0], [0, 0, 0]])

    def test_3(self) -> None:
        graph = SimpleGraph(2)

        graph.AddVertex(5)
        graph.AddVertex(5)

        self.assertEqual(graph.vertex[0].Value, 5)
        self.assertEqual(graph.vertex[1].Value, 5)
        self.assertIsNot(graph.vertex[0], graph.vertex[1])

    def test_4(self) -> None:
        graph = SimpleGraph(1)
        graph.AddVertex(5)

        graph.AddVertex(9)

        self.assertEqual(len(graph.vertex), 1)
        self.assertEqual(graph.vertex[0].Value, 5)

    def test_5(self) -> None:
        graph = SimpleGraph(0)

        graph.AddVertex(5)

        self.assertEqual(graph.vertex, [])
        self.assertEqual(graph.m_adjacency, [])


class TestAddEdge(unittest.TestCase):

    def test_1(self) -> None:
        graph = SimpleGraph(3)
        graph.AddVertex(10)
        graph.AddVertex(20)
        self.assertFalse(graph.IsEdge(0, 1))

        graph.AddEdge(0, 1)

        self.assertTrue(graph.IsEdge(0, 1))
        self.assertTrue(graph.IsEdge(1, 0))
        self.assertEqual(graph.m_adjacency, [[0, 1, 0], [1, 0, 0], [0, 0, 0]])

    def test_2(self) -> None:
        graph = SimpleGraph(2)
        graph.AddVertex(5)
        graph.AddVertex(7)

        graph.AddEdge(0, 1)
        graph.AddEdge(1, 0)

        self.assertEqual(graph.m_adjacency, [[0, 1], [1, 0]])

    def test_3(self) -> None:
        graph = SimpleGraph(2)
        graph.AddVertex(5)

        graph.AddEdge(0, 1)

        self.assertFalse(graph.IsEdge(0, 1))
        self.assertEqual(graph.m_adjacency, [[0, 0], [0, 0]])

    def test_4(self) -> None:
        graph = SimpleGraph(2)
        graph.AddVertex(5)
        graph.AddVertex(7)

        graph.AddEdge(-1, 0)
        graph.AddEdge(0, 2)

        self.assertFalse(graph.IsEdge(-1, 0))
        self.assertFalse(graph.IsEdge(0, 2))
        self.assertEqual(graph.m_adjacency, [[0, 0], [0, 0]])


class TestRemoveEdge(unittest.TestCase):

    def test_1(self) -> None:
        graph = SimpleGraph(2)
        graph.AddVertex(5)
        graph.AddVertex(7)
        graph.AddEdge(0, 1)
        self.assertTrue(graph.IsEdge(0, 1))

        graph.RemoveEdge(0, 1)

        self.assertFalse(graph.IsEdge(0, 1))
        self.assertFalse(graph.IsEdge(1, 0))
        self.assertEqual(graph.m_adjacency, [[0, 0], [0, 0]])
        self.assertEqual(graph.vertex[0].Value, 5)
        self.assertEqual(graph.vertex[1].Value, 7)

    def test_2(self) -> None:
        graph = SimpleGraph(3)
        graph.AddVertex(5)
        graph.AddVertex(7)
        graph.AddVertex(9)
        graph.AddEdge(0, 1)
        graph.AddEdge(1, 2)

        graph.RemoveEdge(1, 0)

        self.assertFalse(graph.IsEdge(0, 1))
        self.assertFalse(graph.IsEdge(1, 0))
        self.assertTrue(graph.IsEdge(1, 2))
        self.assertTrue(graph.IsEdge(2, 1))

    def test_3(self) -> None:
        graph = SimpleGraph(2)
        graph.AddVertex(5)
        graph.AddVertex(7)

        graph.RemoveEdge(0, 1)
        graph.RemoveEdge(0, 1)

        self.assertFalse(graph.IsEdge(0, 1))
        self.assertEqual(graph.m_adjacency, [[0, 0], [0, 0]])


class TestRemoveVertex(unittest.TestCase):

    def test_1(self) -> None:
        graph = SimpleGraph(3)
        graph.AddVertex(10)
        graph.AddVertex(20)
        graph.AddVertex(30)
        graph.AddEdge(0, 1)
        graph.AddEdge(1, 2)
        graph.AddEdge(0, 2)
        self.assertTrue(graph.IsEdge(0, 1))
        self.assertTrue(graph.IsEdge(1, 2))

        graph.RemoveVertex(1)

        self.assertIsNone(graph.vertex[1])
        self.assertEqual(graph.vertex[0].Value, 10)
        self.assertEqual(graph.vertex[2].Value, 30)
        self.assertFalse(graph.IsEdge(0, 1))
        self.assertFalse(graph.IsEdge(1, 2))
        self.assertTrue(graph.IsEdge(0, 2))
        self.assertEqual(graph.m_adjacency, [[0, 0, 1], [0, 0, 0], [1, 0, 0]])

    def test_2(self) -> None:
        graph = SimpleGraph(3)
        graph.AddVertex(10)
        graph.AddVertex(20)
        graph.AddVertex(30)
        graph.AddEdge(0, 1)
        graph.AddEdge(1, 2)
        graph.RemoveVertex(1)

        graph.AddVertex(40)

        self.assertEqual(graph.vertex[1].Value, 40)
        self.assertEqual(graph.vertex[2].Value, 30)
        self.assertFalse(graph.IsEdge(0, 1))
        self.assertFalse(graph.IsEdge(1, 2))
        self.assertEqual(graph.m_adjacency, [[0, 0, 0], [0, 0, 0], [0, 0, 0]])

        graph.AddEdge(1, 2)

        self.assertTrue(graph.IsEdge(1, 2))
        self.assertTrue(graph.IsEdge(2, 1))

    def test_3(self) -> None:
        graph = SimpleGraph(1)
        graph.AddVertex(5)

        graph.RemoveVertex(0)
        graph.RemoveVertex(0)

        self.assertEqual(graph.vertex, [None])
        self.assertEqual(graph.m_adjacency, [[0]])

    def test_4(self) -> None:
        graph = SimpleGraph(2)
        graph.AddVertex(5)
        graph.AddVertex(7)
        graph.AddEdge(0, 1)

        graph.RemoveVertex(-1)
        graph.RemoveVertex(2)

        self.assertEqual(graph.vertex[0].Value, 5)
        self.assertEqual(graph.vertex[1].Value, 7)
        self.assertTrue(graph.IsEdge(0, 1))

    def test_5(self) -> None:
        graph = SimpleGraph(0)

        graph.RemoveVertex(0)
        graph.RemoveEdge(0, 1)

        self.assertFalse(graph.IsEdge(0, 1))
        self.assertEqual(graph.vertex, [])
        self.assertEqual(graph.m_adjacency, [])


class TestIsCyclic(unittest.TestCase):
    def test_1(self) -> None:
        graph = DirectedGraph(2)
        graph.AddVertex(5)
        graph.AddVertex(7)

        graph.AddEdge(0, 1)

        self.assertTrue(graph.IsEdge(0, 1))
        self.assertFalse(graph.IsEdge(1, 0))
        self.assertFalse(graph.IsCyclic())

    def test_2(self) -> None:
        graph = DirectedGraph(2)
        graph.AddVertex(5)
        graph.AddVertex(7)
        graph.AddEdge(0, 1)
        graph.AddEdge(1, 0)
        self.assertTrue(graph.IsCyclic())

        graph.RemoveEdge(0, 1)

        self.assertFalse(graph.IsEdge(0, 1))
        self.assertTrue(graph.IsEdge(1, 0))
        self.assertFalse(graph.IsCyclic())

    def test_3(self) -> None:
        graph = DirectedGraph(3)

        self.assertFalse(graph.IsCyclic())

        graph.AddVertex(5)

        self.assertFalse(graph.IsCyclic())

    def test_4(self) -> None:
        graph = DirectedGraph(1)
        graph.AddVertex(5)

        graph.AddEdge(0, 0)

        self.assertTrue(graph.IsCyclic())

    def test_5(self) -> None:
        graph = DirectedGraph(4)
        graph.AddVertex(5)
        graph.AddVertex(7)
        graph.AddVertex(9)
        graph.AddVertex(11)
        graph.AddEdge(0, 1)
        graph.AddEdge(0, 2)
        graph.AddEdge(1, 3)
        graph.AddEdge(2, 3)

        self.assertFalse(graph.IsCyclic())

    def test_6(self) -> None:
        graph = DirectedGraph(3)
        graph.AddVertex(5)
        graph.AddVertex(7)
        graph.AddVertex(9)
        graph.AddEdge(0, 1)
        graph.AddEdge(1, 2)
        graph.AddEdge(2, 1)

        self.assertTrue(graph.IsCyclic())

    def test_7(self) -> None:
        graph = DirectedGraph(5)
        graph.AddVertex(5)
        graph.AddVertex(7)
        graph.AddVertex(9)
        graph.AddVertex(11)
        graph.AddVertex(13)
        graph.RemoveVertex(1)
        graph.AddEdge(2, 3)
        graph.AddEdge(3, 4)
        graph.AddEdge(4, 2)

        self.assertTrue(graph.IsCyclic())

        graph.RemoveVertex(3)

        self.assertFalse(graph.IsEdge(2, 3))
        self.assertFalse(graph.IsEdge(3, 4))
        self.assertTrue(graph.IsEdge(4, 2))
        self.assertFalse(graph.IsCyclic())

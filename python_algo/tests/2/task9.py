class SimpleTreeNode:

    def __init__(self, val: int, parent: SimpleTreeNode | None):
        self.NodeValue: int = val
        self.Parent: SimpleTreeNode | None = parent
        self.Children: list[SimpleTreeNode] = []


class SimpleTree:

    def __init__(self, root: SimpleTreeNode | None):
        self.Root: SimpleTreeNode | None = root

    def AddChild(self, ParentNode: SimpleTreeNode, NewChild: SimpleTreeNode) -> None:
        NewChild.Parent = ParentNode
        ParentNode.Children.append(NewChild)

    def DeleteNode(self, NodeToDelete: SimpleTreeNode | None) -> None:
        if self.Root is None or self.Root == NodeToDelete or NodeToDelete is None:
            return
        self.DeleteNodeRecursive(self.Root, NodeToDelete)

    def DeleteNodeRecursive(self, NodeNext: SimpleTreeNode, NodeToDelete: SimpleTreeNode) -> None:
        thisNode = NodeNext
        if thisNode == NodeToDelete:
            thisNode.Parent.Children.remove(thisNode)
            thisNode.Parent = None
            return

        for child in thisNode.Children:
            self.DeleteNodeRecursive(child, NodeToDelete)

    def GetAllNodes(self) -> list[SimpleTreeNode]:
        if self.Root is None:
            return []

        result: list[SimpleTreeNode] = []
        self.GetAllNodesRecursive(self.Root, result)
        return result

    def GetAllNodesRecursive(self, node: SimpleTreeNode, result: list[SimpleTreeNode]) -> None:
        result.append(node)
        for child in node.Children:
            self.GetAllNodesRecursive(child, result)

    def FindNodesByValue(self, val: int) -> list[SimpleTreeNode]:
        result: list[SimpleTreeNode] = []
        allNodes = self.GetAllNodes()
        for node in allNodes:
            if node.NodeValue == val:
                result.append(node)
        return result

    def MoveNode(self, OriginalNode: SimpleTreeNode, NewParent: SimpleTreeNode) -> None:
        self.DeleteNode(OriginalNode)
        self.AddChild(NewParent, OriginalNode)

    def Count(self) -> int:
        return len(self.GetAllNodes())

    def LeafCount(self) -> int:
        if self.Root is None:
            return 0

        return self.LeafCountRecursive(self.Root)

    def LeafCountRecursive(self, NextNode: SimpleTreeNode) -> int:
        result = 0
        if not NextNode.Children:
            return 1
        for child in NextNode.Children:
            result += self.LeafCountRecursive(child)
        return result

    # 9.1. Лес чётных деревьев

    # Рефлексия

    # Если нам "не повезло" и общее число вершин оказалось равным нулю или нечётным, то разбить такой лес на чётные
    # деревья оказывается невозможным. В качестве результата возвращаем пустой список.
    # Обходим дерево в post-order стиле и наращиваем счётчик числа вершин в каждом поддереве. Поднимаясь, при
    # прохождении очередного узла проверяем, не является ли результат подсчёта числа потомков чётным. Если да, то
    # "отрезаем" поддерево: добавляем "ребро" в результат, но счётчик только наращиваем. Можно его сбрасывать, но на
    # чётность суммы это не влияет. Если сумма стала чётной во второй и последующие разы, то просто повторяем операцию
    # "отреза".
    # P.S. при переносе упростил GetAllNodes, уж больно коряво я его в прошлый раз написал

    # O(N) / O(N)
    def EvenTrees(self) -> list[SimpleTreeNode]:
        size = self.Count()
        if (size == 0) or (size % 2 == 1):
            return []

        edges: list[SimpleTreeNode] = []
        self.EvenTreesRecursive(self.Root, edges)

        return edges

    def EvenTreesRecursive(self, node: SimpleTreeNode, edges: list[SimpleTreeNode]) -> int:
        size = 1
        for child in node.Children:
            childSize = self.EvenTreesRecursive(child, edges)
            if childSize % 2 == 0:
                edges.append(node)
                edges.append(child)

            size += childSize

        return size
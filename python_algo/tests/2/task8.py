# 8.1. Граф с ненаправленными и невзвешенными рёбрами

# Рефлексия

# Реализуем граф с ненаправленными (при добавлении ребра можно идти как из v1 в v2, так и из v2 в v1;
# удаляется ребро аналогично) и невзвешенными рёбрами. Матрица смежности обладает избыточностью данных, так как явно
# показывает наличие или отсутствие связи каждого узла с каждым. Вкупе со списком узлов это позволяют очень эффективно
# (O(1)) работать со связями двух конкретных узлов. В то же время это приводит и к тому, что операции добавления и
# удаления вершины, поиск всех соседей отрабатывают за O(N) (поиск свободного места в массиве узлов, "зануление" строки
# и колонки, просмотр всей строки или колонки, где находится интересующий нас узел).

class Vertex:

    def __init__(self, val: int):
        self.Value: int = val


class SimpleGraph:

    def __init__(self, size: int):
        self.max_vertex: int = size
        self.m_adjacency: list[list[int]] = [[0] * size for _ in range(size)]
        self.vertex: list[Vertex | None] = [None] * size

    # O(N) / O(1)
    def AddVertex(self, v: int) -> None:
        for index in range(self.max_vertex):
            if self.vertex[index] is not None:
                continue

            self.vertex[index] = Vertex(v)
            return

    # O(N) / O(1)
    def RemoveVertex(self, v: int) -> None:
        if not self.HasVertex(v):
            return

        for i in range(self.max_vertex):
            self.m_adjacency[v][i] = 0
            self.m_adjacency[i][v] = 0

        self.vertex[v] = None

    # O(1) / O(1)
    def IsEdge(self, v1: int, v2: int) -> bool:
        return self.HasVertex(v1) and self.HasVertex(v2) and self.m_adjacency[v1][v2] == 1

    # O(1) / O(1)
    def AddEdge(self, v1: int, v2: int) -> None:
        if not self.HasVertex(v1) or not self.HasVertex(v2):
            return

        self.m_adjacency[v1][v2] = 1
        self.m_adjacency[v2][v1] = 1

    # O(1) / O(1)
    def RemoveEdge(self, v1: int, v2: int) -> None:
        if not self.HasVertex(v1) or not self.HasVertex(v2):
            return

        self.m_adjacency[v1][v2] = 0
        self.m_adjacency[v2][v1] = 0

    def HasVertex(self, v: int) -> bool:
        return 0 <= v < self.max_vertex and self.vertex[v] is not None

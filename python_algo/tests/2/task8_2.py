from task8 import SimpleGraph
from task6 import BalancedBST, BSTNode

# 8.2. Направленный граф с проверкой циклов

# Рефлексия

# AddEdge и RemoveEdge похудели: ребро от v2 к v1 более не устанавливается и не удаляется, так как направление "обратно"
# нужно задавать явно.
#
# В IsCyclic для каждого узла графа делаем следующее:
# 1) добавляем текущий узел в общий для итерации внешнего цикла список посещенных visited. Стартовый узел нам не сильно
# интересен, так как мы знаем, с какого узла начали поиск (start). Именно с ним мы и будем проводить сравнение. visited
# нужен для дальнейшей единообразной обработки, чтобы не попасть в другие возможные в графе циклы, из которых иначе мы
# не сможем выбраться. Альтернативный вариант -- постоянно считать число итераций при обходе, которое не должно быть
# больше размерности массива (выполняем останов). Так сложность растёт даже до O(N^N), так как на каждое ответвление в
# CanReturnTo придётся сделать N проходов с вложенным CanReturnTo;
# 2) находим соседей узла проходом по очередной строчке матрицы;
# 3) проверяем, не является ли сосед стартовым узлом. Да -- искомое найдено, возвращаемся вверх по стеку. Нет --
# переходим к 4;
# 4) проверяем, посещали ли мы уже этот узел. Да -- останавливаем текущую ветку обработки. Нет -- переходим к 5;
# 5) проваливаемся вглубь по стеку с новым текущим (current) узлом;
# 6) если при прохождении всех узлов не нашли цикла, то переходим к следующему стартовому узлу.
#
# Проходимся во внешнем цикле по всем узлам графа, так как мы можем начать не с "нужного" стартового узла, так как
# именно на сравнении с ним строится проверка наличия цикла.

class DirectedGraph(SimpleGraph):

    # O(1) / O(1)
    def AddEdge(self, v1: int, v2: int) -> None:
        if not self.HasVertex(v1) or not self.HasVertex(v2):
            return

        self.m_adjacency[v1][v2] = 1

    # O(1) / O(1)
    def RemoveEdge(self, v1: int, v2: int) -> None:
        if not self.HasVertex(v1) or not self.HasVertex(v2):
            return

        self.m_adjacency[v1][v2] = 0

    # O(N^3) / O(N)
    def IsCyclic(self) -> bool:
        for i in range(self.max_vertex):
            if self.HasVertex(i) and self.CanReturnTo(i, i, set()):
                return True

        return False

    # O(N^2) / O(N)
    def CanReturnTo(self, current: int, start: int, visited: set[int]) -> bool:
        visited.add(current)

        for to in range(self.max_vertex):
            if self.m_adjacency[current][to] == 0:
                continue

            if to == start:
                return True

            if to in visited:
                continue

            if self.CanReturnTo(to, start, visited):
                return True

        return False

# Рекомендации по решению задач задания 6.

# 6.2. Проверка, правильно ли распределены значения в двоичном дереве.

# Рефлексия

# В своём решении проверял на корректность только текущий уровень. Для того чтобы убедиться в упорядоченности всего
# дерева нужна сверяться с меняющимися границами сверху и снизу при прохождении к листам дерева. Надо немного поправить
# реализацию:

class BalancedBSTWithCorrectnessCheck(BalancedBST):

    # O(N) / O(N)
    def IsCorrect(self) -> bool:
        return self.IsCorrectRecursive(self.Root, None, None)

    def IsCorrectRecursive(self, node: BSTNode | None, low: int | None, high: int | None) -> bool:
        if node is None:
            return True

        key = node.NodeKey
        if low is not None and key < low:
            return False
        if high is not None and key >= high:
            return False

        return (
                self.IsCorrectRecursive(node.LeftChild, low, key)
                and self.IsCorrectRecursive(node.RightChild, key, high)
        )

# 6.3. Проверка, сбалансировано ли двоичное дерево.

# Рефлексия

# Эталонное решение идентично моему.


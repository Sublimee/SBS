from task9 import SimpleTree, SimpleTreeNode


# 9.2. Сбалансировать чётное двоичное дерево

# Рефлексия

# Действуем по аналоги с построением бинарного дерева поиска, только не используем сортировку, так как чётное бинарное
# дерево не требует соответствующего свойства.
# Сначала собираем существующие узлы в список через уже имеющийся GetAllNodes. Рекурсивно находим середину переданного
# диапазона, который станет корнем своего поддерева. Таким образом в зависимости от исходного числа узлов получим либо
# полное дерево, либо дерево, где правое и левое поддерево отличаются максимум на 1 узел. Таким образом разница высот
# будет либо 0, либо 1.

class SimpleTreeWithBalance(SimpleTree):

    # O(N) / O(N)
    def BalanceEvenTree(self) -> None:
        nodes = self.GetAllNodes()
        self.Root = self.BuildBalancedSubtree(nodes, 0, len(nodes), None)

    def BuildBalancedSubtree(self, nodes: list[SimpleTreeNode], left: int, right: int,
                             parent: SimpleTreeNode | None) -> SimpleTreeNode | None:
        if left >= right:
            return None

        middle = (left + right) // 2
        node = nodes[middle]
        node.Parent = parent
        node.Children.clear()

        leftChild = self.BuildBalancedSubtree(nodes, left, middle, node)
        if leftChild is not None:
            node.Children.append(leftChild)

        rightChild = self.BuildBalancedSubtree(nodes, middle + 1, right, node)
        if rightChild is not None:
            node.Children.append(rightChild)

        return node


# 9.3. Подсчёт чётных поддеревьев

# Рефлексия
#
# То же самое, что в 9.1, только при поднятии наверх собираем в дополнение к количеству пройденных вершин size, ещё и
# количество найденных чётных деревьев evenTrees по схеме: если на очередном шаге число узлов чётное, то прибавляем 1.
# В некотором смысле задача похожа на задачу подсчёта числа треугольников на картинке:
#    /|\
#   / | \
#  /  |  \

class SimpleTreeWithEvenSubtreeCount(SimpleTree):

    # O(N) / O(N)
    def CountEvenSubtrees(self, node: SimpleTreeNode | None) -> int:
        if node is None:
            return 0

        size, evenTrees = self.CountEvenSubtreesRecursive(node)
        return evenTrees

    def CountEvenSubtreesRecursive(self, node: SimpleTreeNode) -> tuple[int, int]:
        size = 1
        evenTrees = 0
        for child in node.Children:
            childSize, childEvenTrees = self.CountEvenSubtreesRecursive(child)
            size += childSize
            evenTrees += childEvenTrees

        if size % 2 == 0:
            evenTrees += 1

        return size, evenTrees

# Рекомендации по решению задач задания 7.

# 7.4. Поиск максимального элемента в заданном диапазоне значений.

# Рефлексия

# Вообще говоря идея просто с последовательным обходом массива отличная (своей простотой). На практике согласен, что для
# выбора эффективного алгоритма нужна знать, на каких данных будем работать. Если интересующий нас элемент находится
# вверху дерева, то, кажется, что лучше использовать рекурсивный обход, иначе -- обход массива. То есть ориентируемся на
# количество элементов, которые потенциально нужно будет обойти.

# 7.5. Предикативный поиск.

# Рефлексия

# Эталонное решение в целом повторяет мои выводы: в алгоритмах мы можем работать fail-fast как от корня, так и от
# листьев, так как будем использовать свойства упорядоченности кучи, чтобы не перебирать лишние элементы.

# 7.6. Объединение текущей кучи с кучей-параметром.

# Рефлексия

# Как и отмечал, текущее решение модифицирует имеющуюся кучу. Слишком буквально понял слово "текущей" в постановке
# задачи. Действительно, лучше создать отдельную кучу нужного размера и уже её наполнить элементами обеих куч.
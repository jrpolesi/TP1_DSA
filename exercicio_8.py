# No algoritmo Bubble Sort o índice interno sempre vai da esquerda para a direita, encontrando o maior item e levando-o para a direita. Modifique o método bubbleSort() para que ele seja bidirecional. Isso significa que o índice interno primeiro levará o maior item da esquerda para a direita como antes, mas quando alcançar o último, ele se inverterá e levará o menor item da direita para a esquerda. Você precisará de dois índices externos, um à direita (o antigo último) e outro à esquerda.

def bubbleSort(self):
    left = 0
    right = self.__nItems - 1

    while left < right:
        for i in range(left, right):
            if self.__a[i] > self.__a[i + 1]:
                self.swap(i, i + 1)

        right -= 1

        for i in range(right, left, -1):
            if self.__a[i] < self.__a[i - 1]:
                self.swap(i, i - 1)

        left += 1

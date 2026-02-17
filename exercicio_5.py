# A seguinte função (imagem no pdf) encontra o maior número único dentro de um array, mas tem uma eficiência de O(N²). Reescreva a função para que se torne uma eficiência O(N)

def greatestNumber(array):
    greatest = array[0]

    for current in array:
        if current > greatest:
            greatest = current

    return greatest

print(greatestNumber([1, 2, 3, 4, 5]))

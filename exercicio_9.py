# Escreva uma função em Python que implemente o algoritmo Bubble Sort para ordenar uma lista de números em ordem crescente. Em seguida, teste a função com diferentes listas de números e verifique se ela está ordenando corretamente.

def bubble_sort(array):
    array_length = len(array)

    for i in range(array_length):
        has_swapped = False

        for j in range(0, array_length - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
                has_swapped = True
        if not has_swapped:
            break
    return array


input_1 = [5, 3, 8, 4, 2, 1, 6, 7, 9, 10]
print(f"\nInput 1: {input_1}")
print(f"Output 1: {bubble_sort(input_1)}")

input_2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"\nInput 2: {input_2}")
print(f"Output 2: {bubble_sort(input_2)}")

input_3 = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
print(f"\nInput 3: {input_3}")
print(f"Output 3: {bubble_sort(input_3)}")

input_4 = [1, 6, 36, 22, 4, 5, 71, 18, 9, 105]
print(f"\nInput 4: {input_4}")
print(f"Output 4: {bubble_sort(input_4)}")

input_5 = [5, -3, 17, 5, 0, 2, 13, 55]
print(f"\nInput 5: {input_5}")
print(f"Output 5: {bubble_sort(input_5)}")

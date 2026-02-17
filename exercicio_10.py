# Modifique a função bubbleSort() para que ela ordene uma lista de strings em ordem alfabética. Em seguida, teste a função com diferentes listas de strings e verifique se ela está ordenando corretamente.

def bubble_sort(array):
    array_length = len(array)

    for i in range(array_length):
        has_swapped = False

        for j in range(0, array_length - i - 1):
            if array[j].lower() > array[j + 1].lower():
                array[j], array[j + 1] = array[j + 1], array[j]
                has_swapped = True
        if not has_swapped:
            break
    return array


input_1 = ["gato", "elefante", "peixe", "cachorro", "baleia"]
print(f"\nInput 1: {input_1}")
print(f"Output 1: {bubble_sort(input_1)}")

input_2 = ["Gato", "elefante", "Peixe", "cachorro", "Baleia"]
print(f"\nInput 2: {input_2}")
print(f"Output 2: {bubble_sort(input_2)}")

input_3 = ["gato", "elefante", "peixe", "gato", "peixe", "cachorro", "baleia"]
print(f"\nInput 3: {input_3}")
print(f"Output 3: {bubble_sort(input_3)}")

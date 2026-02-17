# A seguinte função aceita um array de strings e retorna um novo array que contém apenas as strings que começam com o caractere "a". Use a Notação Big O para descrever a complexidade de tempo da função.

def selectAStrings(array):
    newArray = []                 # 1

    for i in range(len(array)):   # 1n
        if array[i].startswith("a"):  # 1n
            newArray.append(array[i]) # 1n

    return newArray # 1
